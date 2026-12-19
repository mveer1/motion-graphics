#!/usr/bin/env python3
"""
build-audio.py
Unified voice synthesis and exact timeline measurement for Motion Lab projects.

Resolves voice preset and device-aware defaults via specs/voice-presets.json and
specs/host-profiles.json (src/pipeline/hostprofile.py):
  - 8 GB Apple Silicon Mac  -> VoiceStudio mlx-audio / kokoro (Kokoro-82M-bf16)
  - 16 GB Apple Silicon Mac -> VoiceStudio mlx-audio / voxcpm2 (VoxCPM2-8bit)

Primary execution uses the local VoiceStudio API (http://127.0.0.1:3900) under the
single 'heavy' host lock and flushes model memory afterwards. If VoiceStudio is
unavailable or fails (and fallback is allowed), it emits a prominent fallback
notification and falls back to local Python Kokoro TTS.

Usage:
  python3 scripts/build-audio.py projects/technology/type-a-url
  python3 scripts/build-audio.py type-a-url --voice-preset technical-explainer
  python3 scripts/build-audio.py type-a-url --provider kokoro --voice am_michael --speed 1.05
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import wave
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

REPO_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = REPO_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

try:
    import numpy as np
except ImportError:
    py12 = shutil.which("python3.12") or "/opt/homebrew/bin/python3.12"
    if os.path.exists(py12) and os.path.realpath(sys.executable) != os.path.realpath(py12):
        os.execv(py12, [py12] + sys.argv)
    raise

from pipeline import narration, voicestudio  # noqa: E402
from pipeline.projects import resolve_project  # noqa: E402

SAMPLE_RATE = 24000
SMART_SKILL_SCRIPTS = REPO_ROOT / ".claude" / "skills" / "kokoro-smart-tts-skill" / "scripts"
_SCENE_EFFECT_PRESETS = {"broadcast", "podcast", "warm", "cinematic", "bright", "raw"}


def delegate_to_py312() -> None:
    """Re-run under Homebrew python3.12 when this interpreter lacks kokoro (e.g. for local fallback)."""
    if os.path.realpath(sys.executable) == os.path.realpath("/opt/homebrew/bin/python3.12"):
        return
    py12 = shutil.which("python3.12") or "/opt/homebrew/bin/python3.12"
    if os.path.exists(py12):
        try:
            import kokoro  # noqa: F401
        except ImportError:
            os.execv(py12, [py12] + sys.argv)


def resolve_project_dir(target_str: str) -> Path:
    found = resolve_project(target_str, REPO_ROOT / "projects")
    if found is not None:
        return found.resolve()
    candidate = Path(target_str)
    if candidate.is_dir():
        return candidate.resolve()
    if (REPO_ROOT / target_str).is_dir():
        return (REPO_ROOT / target_str).resolve()

    print(f"Error: Project '{target_str}' not found.", file=sys.stderr)
    sys.exit(1)


def generate_pause_wav(out_path: Path, duration_sec: float = 0.5, sample_rate: int = SAMPLE_RATE) -> None:
    num_samples = int(duration_sec * sample_rate)
    silence = np.zeros(num_samples, dtype=np.int16)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out_path), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(silence.tobytes())


def read_pcm(wav_path: Path) -> Optional[np.ndarray]:
    """int16 mono PCM of a scene clip written by this script, or None if it is not one."""
    try:
        with wave.open(str(wav_path), "rb") as w:
            if w.getnchannels() != 1 or w.getsampwidth() != 2 or w.getframerate() != SAMPLE_RATE:
                return None
            return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
    except (OSError, wave.Error, EOFError):
        return None


def write_pcm16_wav(out_wav: Path, samples_f32: np.ndarray, sample_rate: int = SAMPLE_RATE) -> np.ndarray:
    arr = np.asarray(samples_f32, dtype=np.float32)
    pcm = np.int16(np.clip(np.round(arr * 32767.0), -32768, 32767))
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out_wav), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(pcm.tobytes())
    return pcm


def archive_previous(audio_dir: Path, scene_ids: List[str]) -> Path:
    """Copy narration-full.wav, timeline.json and the named scene clips to audio/history/<when>/."""
    timeline = audio_dir / "timeline.json"
    master = audio_dir / "narration-full.wav"
    ref = timeline if timeline.exists() else master
    label = datetime.fromtimestamp(ref.stat().st_mtime, timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    dest = audio_dir / "history" / label
    n = 1
    while dest.exists():
        n += 1
        dest = audio_dir / "history" / f"{label}-{n}"
    dest.mkdir(parents=True)
    for p in [master, timeline] + [audio_dir / f"{sid}.wav" for sid in scene_ids]:
        if p.exists():
            shutil.copy2(p, dest / p.name)
    return dest


def synth_smart(pipe: Any, text: str, out_wav: Path, voice: str, speed: float, preset: str) -> Optional[np.ndarray]:
    """One scene through kokoro-smart-tts-skill (normalisation, breath groups, edge fades); returns its PCM."""
    if str(SMART_SKILL_SCRIPTS) not in sys.path:
        sys.path.insert(0, str(SMART_SKILL_SCRIPTS))
    from smart_synth import synthesize_smart
    synthesize_smart(text=text, out_path=str(out_wav), preset=preset, voice=voice, speed=speed, lang=voice[0], pipe=pipe)
    return read_pcm(out_wav)


def _single_kokoro_voice(voice_spec: str) -> str:
    """VoiceStudio Kokoro expects one single preset_voice ID (comma blends return HTTP 422)."""
    if "," not in voice_spec:
        return voice_spec.strip()
    primary = voice_spec.split(",", 1)[0].split(":", 1)[0].strip()
    print(f"  [voice-director] Note: VoiceStudio Kokoro takes a single voice ID; using '{primary}' instead of blend '{voice_spec}'.", file=sys.stderr)
    return primary


def _emit_fallback_notice(reason: str, req: Dict[str, Any]) -> None:
    banner = (
        "\n"
        "!" * 65 + "\n"
        f"⚠️  FALLBACK NOTICE: VoiceStudio unavailable ({reason}).\n"
        "    If VoiceStudio is not running, try starting it with: voicestudio voices list\n"
        f"    Falling back to local Python Kokoro TTS (voice={req['fallback_voice']}, host={req['host_profile']}).\n"
        "    Notify the user explicitly that fallback Kokoro TTS was used.\n"
        + "!" * 65
    )
    print(banner, file=sys.stderr, flush=True)


def _matching_scenes(
    old_timeline: Dict[str, Any],
    scenes: List[Dict[str, Any]],
    req: Dict[str, Any],
    active_engine: str,
    force: bool,
) -> Dict[str, Dict[str, Any]]:
    previous: Dict[str, Dict[str, Any]] = {}
    if force:
        return previous
    for old in old_timeline.get("scenes") or []:
        match = next((s for s in scenes if s["id"] == old.get("id")), None)
        if match and narration.scene_matches(old, match, old_timeline, req, active_engine):
            previous[match["id"]] = old
    return previous


def _synth_kokoro_scene(
    pipe: Any,
    text: str,
    out_wav: Path,
    voice: str,
    speed: float,
    prosody_mode: str,
) -> np.ndarray:
    if prosody_mode != "raw":
        pcm = synth_smart(pipe, text, out_wav, voice, speed, prosody_mode.split(":", 1)[1])
        if pcm is None or not len(pcm):
            raise RuntimeError("kokoro-smart-tts-skill returned no audio")
        return pcm

    chunks = []
    for res in pipe(text, voice=voice, speed=speed):
        chunks.append(res.audio.numpy())
    if not chunks:
        raise RuntimeError("KPipeline yielded no audio chunks")
    combined = np.concatenate(chunks)
    return write_pcm16_wav(out_wav, combined, SAMPLE_RATE)


def _synth_voicestudio_scene(
    base_url: str,
    sc: Dict[str, Any],
    idx: int,
    out_wav: Path,
    req: Dict[str, Any],
    scene_spd: float,
    seed_base: int,
) -> np.ndarray:
    model_id = req["model_id"]
    raw_tts = narration.scene_tts_text(sc)
    # Apply client-side unit/magnitude normalization when smart prosody is enabled or non-Kokoro model runs
    normalize_units = req["prosody"] != "raw" or model_id != "kokoro"
    prepared_text, inline_tags = voicestudio.prepare_tts_text(
        raw_tts,
        model_id=model_id,
        normalize_units=normalize_units,
        preset=req["voice_preset"],
    )
    scene_effect = sc.get("preset") if sc.get("preset") in _SCENE_EFFECT_PRESETS else None
    if not scene_effect and inline_tags.get("preset") in _SCENE_EFFECT_PRESETS:
        scene_effect = inline_tags["preset"]
    effect_preset = scene_effect or req["effect_preset"]

    if model_id == "kokoro":
        vs_voice = _single_kokoro_voice(req["voice"])
        vs_profile = None
        vs_instruct = None
        vs_lang = "en"
    else:
        vs_voice = None
        vs_profile = req.get("profile_id")
        vs_instruct = req.get("instruct")
        vs_lang = "English"

    wav_bytes, _, _ = voicestudio.request_generate_wav(
        base_url,
        prepared_text,
        engine=req["engine"],
        voice=vs_voice,
        profile_id=vs_profile,
        instruct=vs_instruct,
        language=vs_lang,
        speed=scene_spd,
        effect_preset=effect_preset,
        wav_bits="16",
        seed=seed_base + idx,
        paragraph_gap_ms=req.get("paragraph_gap_ms", 300),
        max_chunk_chars=800,
        crossfade_ms=50,
        trim_engine_silence=True,
        pronounce=True,
    )
    samples, sr = voicestudio.decode_wav_bytes(wav_bytes)
    if sr != SAMPLE_RATE:
        samples = voicestudio.resample_mono_f32(samples, sr, SAMPLE_RATE)
    return write_pcm16_wav(out_wav, samples, SAMPLE_RATE)


def build_audio(
    project_dir: Path,
    speed_override: Optional[float] = None,
    voice_override: Optional[str] = None,
    pause_sec: Optional[float] = None,
    force: bool = False,
    prosody: Optional[str] = None,
    preset: Optional[str] = None,
    provider_override: Optional[str] = None,
    model_override: Optional[str] = None,
    voice_preset_override: Optional[str] = None,
    profile_id_override: Optional[str] = None,
    instruct_override: Optional[str] = None,
    effect_preset_override: Optional[str] = None,
    fallback_voice_override: Optional[str] = None,
    allow_fallback_override: Optional[bool] = None,
    voicestudio_url: Optional[str] = None,
    seed_override: Optional[int] = None,
    keep_loaded: bool = False,
    json_out: bool = False,
) -> Dict[str, Any]:
    audio_dir = project_dir / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)

    req = narration.resolve_request(
        project_dir,
        speed=speed_override,
        voice=voice_override,
        pause=pause_sec,
        prosody=prosody,
        preset=preset,
        provider=provider_override,
        model=model_override,
        voice_preset=voice_preset_override,
        profile_id=profile_id_override,
        instruct=instruct_override,
        effect_preset=effect_preset_override,
        fallback_voice=fallback_voice_override,
        allow_fallback=allow_fallback_override,
    )
    speed, pause_sec, scenes = req["speed"], req["pause"], req["scenes"]
    fps = 30
    if (project_dir / "project.json").exists():
        fps = json.loads((project_dir / "project.json").read_text(encoding="utf-8")).get("fps", 30)

    if not scenes:
        print(
            f"Error: No scenes found to synthesize (neither {project_dir / 'src' / 'narration.json'} "
            "nor a scene_blueprint in research.json).",
            file=sys.stderr,
        )
        sys.exit(1)

    vp_spec = narration.load_voice_presets()
    base_url = voicestudio.resolve_base_url(vp_spec, voicestudio_url)
    seed_base = int(seed_override if seed_override is not None else (vp_spec.get("voicestudio") or {}).get("seed", 42))

    intended_provider = req["provider"]
    intended_engine = (
        narration.voicestudio_engine_label(req["engine"], req["model_id"])
        if intended_provider == "voicestudio"
        else narration.engine_label()
    )

    old_timeline: Dict[str, Any] = {}
    if (audio_dir / "timeline.json").exists():
        try:
            old_timeline = json.loads((audio_dir / "timeline.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            old_timeline = {}

    active_provider = intended_provider
    active_engine = intended_engine
    active_voice = req["voice"]
    active_model_id = req["model_id"] if active_provider == "voicestudio" else "kokoro"
    active_model_repo = req["model_repo"] if active_provider == "voicestudio" else "hexgrad/Kokoro-82M"
    fallback_used = False
    fallback_reason: Optional[str] = None

    # Reuse check before probing/loading heavy backends when everything already matches intended backend
    previous = _matching_scenes(old_timeline, scenes, req, active_engine, force)
    state, reasons = narration.narration_state(project_dir, req)
    needs_synth = force or len(previous) < len(scenes) or not (audio_dir / "narration-full.wav").exists()

    if needs_synth and active_provider == "voicestudio":
        vs_cfg = vp_spec.get("voicestudio") or {}
        ready, reason, _ = voicestudio.ensure_voicestudio_ready(
            base_url,
            engine=req["engine"],
            model_id=req["model_id"],
            model_repo=req["model_repo"],
            timeout=float(vs_cfg.get("health_timeout_sec", 4.0)),
            auto_start=bool(vs_cfg.get("auto_start", True)),
            startup_timeout_sec=float(vs_cfg.get("startup_timeout_sec", 60.0)),
        )
        if not ready:
            if not req["allow_fallback"]:
                print(
                    f"Error: VoiceStudio is required (--no-fallback / allow_fallback=false) but unavailable: {reason}. "
                    "If VoiceStudio is not running, try starting it with: voicestudio voices list",
                    file=sys.stderr,
                )
                sys.exit(1)
            fallback_used = True
            fallback_reason = reason
            _emit_fallback_notice(reason, req)
            active_provider = "kokoro"
            active_engine = narration.engine_label()
            active_voice = req["fallback_voice"]
            active_model_id = "kokoro"
            active_model_repo = "hexgrad/Kokoro-82M"
            req_fb = dict(req, voice=active_voice)
            previous = _matching_scenes(old_timeline, scenes, req_fb, active_engine, force)

    print("=" * 65)
    print(f"🎙️  MOTION LAB AUDIO ENGINE: {project_dir.name}")
    print("=" * 65)
    print(f"  • Host Profile:   {req['host_profile']}")
    print(f"  • Voice Preset:   {req['voice_preset']} ({req['preset_source']})")
    print(f"  • Backend:        {active_provider} ({active_engine})")
    if active_provider == "voicestudio" and req["model_id"] != "kokoro":
        print(f"  • Voice Config:   profile_id={req.get('profile_id') or '-'} | effect={req['effect_preset']} | label={active_voice}")
    else:
        print(f"  • Voice Persona:  {active_voice}" + (f" | effect={req['effect_preset']}" if active_provider == "voicestudio" else ""))
    print(f"  • Speech Speed:   {speed}x (configurable)")
    print(f"  • Inter-Scene:    {pause_sec}s pause buffer")
    print(f"  • Prosody:        {req['prosody']}")
    if fallback_used:
        print(f"  • Fallback:       ACTIVE -> local Kokoro ({fallback_reason})")

    redo = [s["id"] for s in scenes if s["id"] not in previous]
    gone = [s.get("id") for s in old_timeline.get("scenes") or [] if s.get("id") not in {x["id"] for x in scenes}]
    if (audio_dir / "narration-full.wav").exists() and (redo or gone or state != "current"):
        why = "; ".join(reasons) or ("forced" if force else f"engine {old_timeline.get('engine')} -> {active_engine}")
        dest = archive_previous(audio_dir, redo + gone)
        print(f"  • Previous audio: {state} ({why}); kept in {dest.relative_to(project_dir)}")

    pause_wav = audio_dir / "pause.wav"
    generate_pause_wav(pause_wav, duration_sec=pause_sec)

    def _run_kokoro_pass(target_voice: str, target_engine: str, reuse_map: Dict[str, Any]) -> tuple[List[Dict[str, Any]], List[np.ndarray], float]:
        pipe = None
        tl_scenes: List[Dict[str, Any]] = []
        master_parts: List[np.ndarray] = []
        cursor = 0.0
        for i, sc in enumerate(scenes):
            sid = sc["id"]
            title = sc["title"]
            text = narration.scene_tts_text(sc)
            scene_spd = narration.scene_speed(sc, req)
            out_wav = audio_dir / f"{sid}.wav"
            pcm = read_pcm(out_wav) if sid in reuse_map else None
            reused = pcm is not None
            if pcm is None:
                if pipe is None:
                    from kokoro import KPipeline
                    pipe = KPipeline(lang_code=target_voice[0])
                pcm = _synth_kokoro_scene(pipe, text, out_wav, target_voice, scene_spd, req["prosody"])

            dur = len(pcm) / float(SAMPLE_RATE)
            start_t = round(cursor, 3)
            end_t = round(cursor + dur, 3)
            master_parts.append(pcm)
            entry: Dict[str, Any] = {
                "id": sid,
                "title": title,
                "text": sc["text"],
                "speed": scene_spd,
                "clip_path": f"audio/{sid}.wav",
                "duration_sec": round(dur, 3),
                "start_time_sec": start_t,
                "end_time_sec": end_t,
            }
            if sc.get("tts_text") is not None and sc["tts_text"] != sc["text"]:
                entry["tts_text"] = sc["tts_text"]
            tl_scenes.append(entry)
            time_range = f"{start_t:05.2f}s -> {end_t:05.2f}s"
            print(f"{sid:<10} | {dur:05.2f}s     | {time_range:<18} | {title}{' (reused)' if reused else ''}")
            cursor += dur
            if i < len(scenes) - 1:
                master_parts.append(np.zeros(int(pause_sec * SAMPLE_RATE), dtype=np.int16))
                cursor += pause_sec
        return tl_scenes, master_parts, cursor

    print("-" * 65)
    print(f"{'Scene ID':<10} | {'Duration':<10} | {'Timeline Range':<18} | {'Title'}")
    print("-" * 65)

    timeline_scenes: List[Dict[str, Any]] = []
    pcm_chunks_master: List[np.ndarray] = []

    if active_provider == "voicestudio":
        vs_ensured = False
        try:
            cursor = 0.0
            for i, sc in enumerate(scenes):
                sid = sc["id"]
                title = sc["title"]
                scene_spd = narration.scene_speed(sc, req)
                out_wav = audio_dir / f"{sid}.wav"
                pcm = read_pcm(out_wav) if sid in previous else None
                reused = pcm is not None
                if pcm is None:
                    if not vs_ensured:
                        voicestudio.ensure_voicestudio_model(
                            base_url,
                            req["engine"],
                            req["model_id"],
                            model_repo=req["model_repo"],
                        )
                        vs_ensured = True
                    pcm = _synth_voicestudio_scene(base_url, sc, i, out_wav, req, scene_spd, seed_base)

                dur = len(pcm) / float(SAMPLE_RATE)
                start_t = round(cursor, 3)
                end_t = round(cursor + dur, 3)
                pcm_chunks_master.append(pcm)
                entry = {
                    "id": sid,
                    "title": title,
                    "text": sc["text"],
                    "speed": scene_spd,
                    "clip_path": f"audio/{sid}.wav",
                    "duration_sec": round(dur, 3),
                    "start_time_sec": start_t,
                    "end_time_sec": end_t,
                }
                if sc.get("tts_text") is not None and sc["tts_text"] != sc["text"]:
                    entry["tts_text"] = sc["tts_text"]
                timeline_scenes.append(entry)
                time_range = f"{start_t:05.2f}s -> {end_t:05.2f}s"
                print(f"{sid:<10} | {dur:05.2f}s     | {time_range:<18} | {title}{' (reused)' if reused else ''}")
                cursor += dur
                if i < len(scenes) - 1:
                    pcm_chunks_master.append(np.zeros(int(pause_sec * SAMPLE_RATE), dtype=np.int16))
                    cursor += pause_sec
        except Exception as exc:
            if not req["allow_fallback"]:
                print(f"Error: VoiceStudio synthesis failed and fallback is disabled: {exc}", file=sys.stderr)
                sys.exit(1)
            fallback_used = True
            fallback_reason = f"VoiceStudio synthesis error: {exc}"
            _emit_fallback_notice(fallback_reason, req)
            active_provider = "kokoro"
            active_engine = narration.engine_label()
            active_voice = req["fallback_voice"]
            active_model_id = "kokoro"
            active_model_repo = "hexgrad/Kokoro-82M"
            timeline_scenes, pcm_chunks_master, _ = _run_kokoro_pass(active_voice, active_engine, {})
        finally:
            if vs_ensured and not keep_loaded:
                voicestudio.flush_voicestudio_memory(base_url)
    else:
        timeline_scenes, pcm_chunks_master, _ = _run_kokoro_pass(active_voice, active_engine, previous)

    master_wav = audio_dir / "narration-full.wav"
    master_pcm = np.concatenate(pcm_chunks_master)
    with wave.open(str(master_wav), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(SAMPLE_RATE)
        wav.writeframes(master_pcm.tobytes())

    total_duration = round(len(master_pcm) / float(SAMPLE_RATE), 3)

    timeline_data: Dict[str, Any] = {
        "project": project_dir.name,
        "provider": active_provider,
        "engine": active_engine,
        "model_id": active_model_id,
        "model_repo": active_model_repo,
        "voice_preset": req["voice_preset"],
        "voice": active_voice,
        "profile_id": req.get("profile_id") if active_provider == "voicestudio" and req["model_id"] != "kokoro" else None,
        "effect_preset": req["effect_preset"] if active_provider == "voicestudio" else None,
        "host_profile": req["host_profile"],
        "intended_provider": intended_provider,
        "intended_engine": intended_engine,
        "fallback_used": fallback_used,
        "fallback_reason": fallback_reason,
        "speed": speed,
        "pause_sec": pause_sec,
        "prosody": req["prosody"],
        "total_duration_sec": total_duration,
        "target_fps": fps,
        "total_frames": int(np.ceil(total_duration * fps)),
        "scenes": timeline_scenes,
    }

    timeline_json = audio_dir / "timeline.json"
    with open(timeline_json, "w", encoding="utf-8") as f:
        json.dump(timeline_data, f, indent=2)

    print("-" * 65)
    print(f"✅ Total Narration Duration: {total_duration:05.2f}s ({timeline_data['total_frames']} frames @ {fps}fps)")
    try:
        rel_master = master_wav.relative_to(REPO_ROOT)
        rel_tl = timeline_json.relative_to(REPO_ROOT)
    except ValueError:
        rel_master, rel_tl = master_wav, timeline_json
    print(f"📁 Master Audio:            {rel_master}")
    print(f"🗺️  Timeline Map:            {rel_tl}")
    if fallback_used:
        print(f"⚠️  USER NOTIFICATION REQUIRED: synthesized via local Kokoro fallback ({active_voice}) because {fallback_reason}")
    if old_timeline.get("scenes"):
        shifts = narration.scene_shifts(old_timeline, timeline_data, 1.0 / fps)
        if shifts:
            print("⚠️  Scene timing moved; cue times copied from the old timeline into src/ need re-timing:")
            for line in shifts:
                print(f"     {line}")
    print("=" * 65)

    if json_out:
        print(json.dumps({
            "project": project_dir.name,
            "provider": active_provider,
            "engine": active_engine,
            "model_id": active_model_id,
            "voice": active_voice,
            "voice_preset": req["voice_preset"],
            "host_profile": req["host_profile"],
            "fallback_used": fallback_used,
            "fallback_reason": fallback_reason,
            "total_duration_sec": total_duration,
        }))

    return timeline_data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Unified Motion Lab Audio Synthesizer & Timeline Map")
    parser.add_argument("project", help="Project name or path (e.g. benchmark-neural-network)")
    parser.add_argument("--speed", type=float, default=None, help="Voice speed modifier (e.g. 1.15)")
    parser.add_argument("--voice", default=None, help="Kokoro voice persona (e.g. am_michael, af_bella)")
    parser.add_argument(
        "--pause",
        type=float,
        default=None,
        help="Inter-scene pause in seconds (default: research.json acoustic_guidance, else preset/0.5)",
    )
    parser.add_argument("--force", action="store_true", help="Re-synthesise every scene, even unchanged ones")
    parser.add_argument(
        "--prosody",
        choices=["raw", "smart"],
        default=None,
        help="raw (default): standard synthesis; smart: kokoro-smart-tts-skill normalization and breath groups",
    )
    parser.add_argument("--preset", default=None, help="Smart-prosody preset (technical-explainer, documentary, conversational, storytelling, energetic)")
    parser.add_argument("--voice-preset", default=None, help="Unified voice preset ID from specs/voice-presets.json")
    parser.add_argument("--provider", choices=["auto", "voicestudio", "kokoro"], default=None, help="TTS provider (default auto -> VoiceStudio with Kokoro fallback)")
    parser.add_argument("--model", default=None, help="Explicit VoiceStudio model_id (e.g. kokoro, voxcpm2)")
    parser.add_argument("--profile-id", default=None, help="VoiceStudio profile_id for cloning/design models (e.g. demo0001)")
    parser.add_argument("--instruct", default=None, help="VoiceStudio style instruction for VoxCPM2")
    parser.add_argument("--effect-preset", choices=["broadcast", "podcast", "warm", "cinematic", "bright", "raw"], default=None, help="VoiceStudio DSP effect preset")
    parser.add_argument("--fallback-voice", default=None, help="Kokoro fallback voice ID if VoiceStudio is unavailable")
    parser.add_argument("--no-fallback", action="store_true", help="Fail instead of falling back to local Kokoro TTS")
    parser.add_argument("--url", default=None, help="VoiceStudio base URL override (default http://127.0.0.1:3900)")
    parser.add_argument("--seed", type=int, default=None, help="Deterministic seed override")
    parser.add_argument("--keep-loaded", action="store_true", help="Keep VoiceStudio model loaded after synthesis")
    parser.add_argument("--json", action="store_true", help="Print compact JSON summary line after synthesis")
    args = parser.parse_args()

    if args.provider == "kokoro":
        delegate_to_py312()
    p_dir = resolve_project_dir(args.project)
    from pipeline.hostlock import heavy_lock

    with heavy_lock("tts", slug=p_dir.name):
        build_audio(
            p_dir,
            speed_override=args.speed,
            voice_override=args.voice,
            pause_sec=args.pause,
            force=args.force,
            prosody=args.prosody,
            preset=args.preset,
            provider_override=args.provider,
            model_override=args.model,
            voice_preset_override=args.voice_preset,
            profile_id_override=args.profile_id,
            instruct_override=args.instruct,
            effect_preset_override=args.effect_preset,
            fallback_voice_override=args.fallback_voice,
            allow_fallback_override=False if args.no_fallback else None,
            voicestudio_url=args.url,
            seed_override=args.seed,
            keep_loaded=args.keep_loaded,
            json_out=args.json,
        )
