#!/usr/bin/env python3
"""
synth-and-measure.py — Voice Director Speech Synthesizer & Timing Measurement.

Resolves voice presets from specs/voice-presets.json and device defaults from
specs/host-profiles.json (8 GB Mac -> VoiceStudio kokoro; 16 GB Mac -> VoiceStudio voxcpm2).
Calls local VoiceStudio first under the host lock and falls back to local Python Kokoro TTS
(with a prominent warning + fallback_used=true metadata so the agent notifies the user).

Usage:
  python3 .claude/skills/voice-director/scripts/synth-and-measure.py --text "Your text" --out clip.wav
  python3 .claude/skills/voice-director/scripts/synth-and-measure.py --text "Your text" --out clip.wav --preset documentary
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import traceback
import wave
from pathlib import Path
from typing import Any, Dict, Optional

REPO_ROOT = Path(__file__).resolve().parents[4]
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

from pipeline import hostprofile, narration, voicestudio  # noqa: E402
from pipeline.hostlock import heavy_lock  # noqa: E402

SAMPLE_RATE = 24000
SMART_SKILL_SCRIPTS = REPO_ROOT / ".claude" / "skills" / "kokoro-smart-tts-skill" / "scripts"


def _write_pcm16_wav(out_path: str, samples_f32: np.ndarray, sr: int = SAMPLE_RATE) -> float:
    os.makedirs(os.path.dirname(os.path.abspath(out_path)) or ".", exist_ok=True)
    pcm = np.int16(np.clip(np.round(np.asarray(samples_f32, dtype=np.float32) * 32767.0), -32768, 32767))
    with wave.open(out_path, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sr)
        wav.writeframes(pcm.tobytes())
    return len(pcm) / float(sr)


def _synth_kokoro_local(
    text: str,
    out_path: str,
    *,
    voice: str,
    speed: float,
    lang: str,
    smart_preset: str,
    smart: bool,
) -> Dict[str, Any]:
    os.makedirs(os.path.dirname(os.path.abspath(out_path)) or ".", exist_ok=True)
    if smart and SMART_SKILL_SCRIPTS.exists():
        if str(SMART_SKILL_SCRIPTS) not in sys.path:
            sys.path.insert(0, str(SMART_SKILL_SCRIPTS))
        from smart_synth import synthesize_smart

        res = synthesize_smart(
            text=text,
            out_path=out_path,
            preset=smart_preset,
            voice=voice,
            speed=speed,
            lang=lang,
            raw_baseline=False,
        )
        return {
            "duration_seconds": res["duration_sec"],
            "cadence_wps": res["cadence_wps"],
            "words": res["word_count"],
            "voice": res["voice"],
            "speed": res["speed"],
        }

    from kokoro import KPipeline
    pipe = KPipeline(lang_code=lang)
    chunks = [res.audio.numpy() for res in pipe(text, voice=voice, speed=speed)]
    if not chunks:
        raise RuntimeError("Local Kokoro KPipeline yielded no audio chunks")
    dur = _write_pcm16_wav(out_path, np.concatenate(chunks), SAMPLE_RATE)
    words = len(text.split())
    return {
        "duration_seconds": round(dur, 3),
        "cadence_wps": round(words / dur, 2) if dur > 0 else 0.0,
        "words": words,
        "voice": voice,
        "speed": speed,
    }


def run(
    text: str,
    out_path: str,
    *,
    voice: Optional[str] = None,
    speed: Optional[float] = None,
    lang: str = "a",
    preset: str = "technical-explainer",
    provider: str = "auto",
    model: Optional[str] = None,
    profile_id: Optional[str] = None,
    instruct: Optional[str] = None,
    effect_preset: Optional[str] = None,
    url: Optional[str] = None,
    seed: Optional[int] = None,
    smart: bool = True,
    allow_fallback: bool = True,
    keep_loaded: bool = False,
) -> Dict[str, Any]:
    vp_spec = narration.load_voice_presets()
    presets = vp_spec.get("presets", {})
    preset_cfg = presets.get(preset) or presets.get("technical-explainer") or {}
    host_tts = hostprofile.default_tts_config()
    host_id = host_tts["host_profile"]

    intended_provider = host_tts.get("provider", "voicestudio") if provider == "auto" else provider
    model_id = model or host_tts.get("model_id", "kokoro")
    model_repo = (
        {"kokoro": "mlx-community/Kokoro-82M-bf16", "voxcpm2": "mlx-community/VoxCPM2-8bit"}.get(model_id)
        or host_tts.get("model_repo")
    )
    eff_speed = float(speed if speed is not None else preset_cfg.get("speed", 1.12))
    eff_effect = effect_preset or preset_cfg.get("effect_preset") or host_tts.get("default_effect_preset", "broadcast")
    eff_voice = voice or preset_cfg.get("kokoro_voice") or host_tts.get("default_voice", "am_michael")
    fb_cfg = preset_cfg.get("fallback") or {}
    fallback_voice = (
        voice if (voice and voice != "am_adam") else fb_cfg.get("voice") or host_tts.get("fallback_voice", "am_michael")
    )
    smart_preset = fb_cfg.get("smart_preset") or (
        preset if preset in {"technical-explainer", "documentary", "conversational", "storytelling", "energetic"} else "technical-explainer"
    )
    vox_cfg = preset_cfg.get("voxcpm2") or {}
    if profile_id is not None:
        eff_profile = profile_id or None
    elif instruct is not None:
        eff_profile = None
    else:
        eff_profile = vox_cfg.get("profile_id")
    eff_instruct = instruct if instruct is not None else vox_cfg.get("instruct")
    if model_id == "voxcpm2" and not eff_profile and not eff_instruct:
        eff_profile = host_tts.get("default_profile_id")

    base_url = voicestudio.resolve_base_url(vp_spec, url)
    eff_seed = int(seed if seed is not None else (vp_spec.get("voicestudio") or {}).get("seed", 42))

    fallback_used = False
    fallback_reason: Optional[str] = None
    active_provider = intended_provider

    with heavy_lock("tts", slug="synth-and-measure"):
        if active_provider == "voicestudio":
            vs_cfg = vp_spec.get("voicestudio") or {}
            ready, reason, _ = voicestudio.ensure_voicestudio_ready(
                base_url,
                engine=host_tts.get("engine", "mlx-audio"),
                model_id=model_id,
                model_repo=model_repo,
                timeout=float(vs_cfg.get("health_timeout_sec", 4.0)),
                auto_start=bool(vs_cfg.get("auto_start", True)),
                startup_timeout_sec=float(vs_cfg.get("startup_timeout_sec", 60.0)),
            )
            if not ready:
                if not allow_fallback:
                    raise RuntimeError(
                        f"VoiceStudio unavailable and --no-fallback is set: {reason}. "
                        "If VoiceStudio is not running, try starting it with: voicestudio voices list"
                    )
                fallback_used = True
                fallback_reason = reason
                active_provider = "kokoro"
            else:
                vs_ensured = False
                try:
                    voicestudio.ensure_voicestudio_model(
                        base_url,
                        host_tts.get("engine", "mlx-audio"),
                        model_id,
                        model_repo=model_repo,
                    )
                    vs_ensured = True
                    prep_text, _ = voicestudio.prepare_tts_text(
                        text,
                        model_id=model_id,
                        normalize_units=smart or model_id != "kokoro",
                        preset=preset,
                    )
                    single_voice = eff_voice.split(",", 1)[0].split(":", 1)[0].strip() if model_id == "kokoro" else None
                    wav_bytes, _, _ = voicestudio.request_generate_wav(
                        base_url,
                        prep_text,
                        engine=host_tts.get("engine", "mlx-audio"),
                        voice=single_voice,
                        profile_id=eff_profile if model_id != "kokoro" else None,
                        instruct=eff_instruct if model_id != "kokoro" else None,
                        language="en" if model_id == "kokoro" else "English",
                        speed=eff_speed,
                        effect_preset=eff_effect,
                        wav_bits="16",
                        seed=eff_seed,
                        paragraph_gap_ms=int(preset_cfg.get("paragraph_gap_ms", 300)),
                        trim_engine_silence=True,
                        pronounce=True,
                    )
                    samples, sr = voicestudio.decode_wav_bytes(wav_bytes)
                    if sr != SAMPLE_RATE:
                        samples = voicestudio.resample_mono_f32(samples, sr, SAMPLE_RATE)
                    dur = _write_pcm16_wav(out_path, samples, SAMPLE_RATE)
                    words = len(text.split())
                    payload = {
                        "ok": True,
                        "path": out_path,
                        "provider": "voicestudio",
                        "engine": f"voicestudio:{host_tts.get('engine', 'mlx-audio')}:{model_id}",
                        "model_id": model_id,
                        "host_profile": host_id,
                        "preset": preset,
                        "effect_preset": eff_effect,
                        "voice": single_voice or eff_voice,
                        "profile_id": eff_profile if model_id != "kokoro" else None,
                        "speed": eff_speed,
                        "chars": len(text),
                        "words": words,
                        "duration_seconds": round(dur, 3),
                        "cadence_wps": round(words / dur, 2) if dur > 0 else 0.0,
                        "sample_rate": SAMPLE_RATE,
                        "fallback_used": False,
                        "fallback_reason": None,
                    }
                    print(json.dumps(payload, indent=2))
                    return payload
                except Exception as exc:
                    if not allow_fallback:
                        raise
                    fallback_used = True
                    fallback_reason = f"VoiceStudio synthesis error: {exc}"
                    active_provider = "kokoro"
                finally:
                    if vs_ensured and not keep_loaded:
                        voicestudio.flush_voicestudio_memory(base_url)

        if fallback_used:
            print(
                f"⚠️  FALLBACK NOTICE: VoiceStudio unavailable ({fallback_reason}). "
                "If VoiceStudio is not running, try starting it with: voicestudio voices list. "
                f"Using local Kokoro TTS fallback (voice={fallback_voice}); notify the user.",
                file=sys.stderr,
                flush=True,
            )

        res = _synth_kokoro_local(
            text,
            out_path,
            voice=fallback_voice if fallback_used else eff_voice,
            speed=eff_speed,
            lang=lang,
            smart_preset=smart_preset,
            smart=smart,
        )
        payload = {
            "ok": True,
            "path": out_path,
            "provider": "kokoro",
            "engine": narration.engine_label(),
            "model_id": "kokoro",
            "host_profile": host_id,
            "preset": preset,
            "voice": res["voice"],
            "speed": res["speed"],
            "chars": len(text),
            "words": res["words"],
            "duration_seconds": res["duration_seconds"],
            "cadence_wps": res["cadence_wps"],
            "sample_rate": SAMPLE_RATE,
            "fallback_used": fallback_used,
            "fallback_reason": fallback_reason,
            "intended_provider": intended_provider,
            "intended_model": model_id,
        }
        print(json.dumps(payload, indent=2))
        return payload


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Voice Director Speech Synthesizer (VoiceStudio + Kokoro fallback)")
    p.add_argument("--text", help="Text to synthesize")
    p.add_argument("--text-file", type=Path, help="UTF-8 text file to synthesize")
    p.add_argument("--out", required=True, help="Output WAV path")
    p.add_argument("--preset", default="technical-explainer", help="Preset ID from specs/voice-presets.json")
    p.add_argument("--provider", choices=["auto", "voicestudio", "kokoro"], default="auto", help="TTS provider (default auto)")
    p.add_argument("--model", default=None, help="Explicit VoiceStudio model_id (kokoro, voxcpm2)")
    p.add_argument("--voice", default=None, help="Kokoro voice ID override (avoid am_adam)")
    p.add_argument("--profile-id", default=None, help="VoiceStudio profile_id override for voxcpm2")
    p.add_argument("--instruct", default=None, help="VoiceStudio style instruction for voxcpm2")
    p.add_argument("--effect-preset", default=None, help="VoiceStudio DSP preset (broadcast, podcast, warm, cinematic, bright, raw)")
    p.add_argument("--speed", type=float, default=None, help="Speed multiplier")
    p.add_argument("--lang", default="a", help="Local Kokoro language code (a=en-us, b=en-gb)")
    p.add_argument("--url", default=None, help="VoiceStudio base URL override")
    p.add_argument("--seed", type=int, default=None, help="Deterministic seed override")
    p.add_argument("--raw", action="store_true", help="Disable smart preprocessing")
    p.add_argument("--no-fallback", action="store_true", help="Fail instead of falling back to local Kokoro TTS")
    p.add_argument("--keep-loaded", action="store_true", help="Keep VoiceStudio model loaded after synthesis")
    args = p.parse_args()

    txt = args.text if args.text is not None else (args.text_file.read_text(encoding="utf-8") if args.text_file else None)
    if not txt:
        p.error("Provide --text or --text-file")

    try:
        run(
            txt,
            args.out,
            voice=args.voice,
            speed=args.speed,
            lang=args.lang,
            preset=args.preset,
            provider=args.provider,
            model=args.model,
            profile_id=args.profile_id,
            instruct=args.instruct,
            effect_preset=args.effect_preset,
            url=args.url,
            seed=args.seed,
            smart=not args.raw,
            allow_fallback=not args.no_fallback,
            keep_loaded=args.keep_loaded,
        )
    except Exception as e:
        print(json.dumps({"ok": False, "error": str(e)}), file=sys.stderr)
        traceback.print_exc(file=sys.stderr)
        sys.exit(1)
