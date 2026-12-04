#!/usr/bin/env python3
"""
voicestudio-tts.py
Mythical storytelling and studio narration synthesis via the local VoiceStudio API
(mlx-audio / Kokoro-82M) with saved warm/cinematic presets, dynamic passage pacing,
16/24/32-bit quality tiers, Sanskrit IPA phonetics, and 8 GB Apple Silicon locking.

Examples:
  python3 scripts/voicestudio-tts.py --list-presets
  python3 scripts/voicestudio-tts.py --text "..." --out out/storytelling/clip.wav --preset dynamic --quality high
  python3 scripts/voicestudio-tts.py --text-file story.txt --out out/storytelling/story.wav --preset warm --quality standard
  python3 scripts/voicestudio-tts.py --narration projects/demo/src/narration.json --out-dir projects/demo/audio --preset dynamic
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

from pipeline import hostprofile, narration, voicestudio as vs  # noqa: E402
from pipeline.hostlock import heavy_lock  # noqa: E402


def _output_paths(out_path: Path, count: int) -> list[Path]:
    if count <= 1:
        return [out_path]
    stem, suffix = out_path.stem, out_path.suffix or ".wav"
    return [out_path.with_name(f"{stem}-part-{i + 1:02d}{suffix}") for i in range(count)]


def _synthesize_narration_json(args: argparse.Namespace, spec: dict[str, Any], base_url: str) -> int:
    data = json.loads(args.narration.read_text(encoding="utf-8"))
    scenes = data.get("scenes", [])
    if not scenes:
        print(f"Error: No scenes in {args.narration}", file=sys.stderr)
        return 1

    out_dir = args.out_dir or (args.narration.parent.parent / "audio")
    out_dir.mkdir(parents=True, exist_ok=True)
    preset_cfg = spec["presets"][args.preset]
    q = spec["quality_tiers"][args.quality]
    wav_bits = args.bits or q["wav_bits"]
    sample_rate = int(spec["api"].get("sample_rate", 24000))
    voice = args.voice or spec["api"]["voice"]
    language = args.language or spec["api"]["language"]
    ipa = None if args.no_ipa else vs.IPACompiler(spec.get("phonetics_ipa", {}))
    pause_sec = float(preset_cfg.get("chapter_pause_s", 0.5))

    vs.ensure_voicestudio_model(base_url, spec["api"]["engine"], spec["api"]["model_id"], model_repo=spec["api"].get("model_repo"))

    timeline_scenes: list[dict[str, Any]] = []
    merged_parts: list[np.ndarray] = []
    cur_t = 0.0

    model_id = spec["api"]["model_id"]
    for idx, sc in enumerate(scenes):
        sid = sc.get("id", f"s{idx + 1}")
        raw_txt = sc.get("text", "")
        tts_txt, tags = vs.prepare_tts_text(raw_txt, ipa, model_id=model_id)
        style = vs.resolve_paragraph_style(
            raw_txt,
            tags,
            preset_cfg,
            speed_override=sc.get("speed") if sc.get("speed") is not None else args.speed,
            effect_override=sc.get("preset") or args.effect_preset,
        )
        wav_bytes, _, _ = vs.request_generate_wav(
            base_url,
            tts_txt,
            engine=spec["api"]["engine"],
            voice=voice if model_id == "kokoro" else None,
            profile_id=(args.profile_id or "demo0001") if model_id != "kokoro" and not args.instruct else args.profile_id,
            instruct=args.instruct if model_id != "kokoro" else None,
            language=language,
            speed=style["speed"],
            effect_preset=style["effect_preset"],
            wav_bits=wav_bits,
            seed=int(args.seed if args.seed is not None else spec["api"].get("seed", 42)),
            paragraph_gap_ms=style["paragraph_gap_ms"],
            max_chunk_chars=int(q["max_chunk_chars"]),
            crossfade_ms=int(q["crossfade_ms"]),
            trim_engine_silence=bool(q["trim_engine_silence"]),
            pronounce=bool(q["pronounce"]),
        )
        samples, sr = vs.decode_wav_bytes(wav_bytes)
        if sr != sample_rate:
            samples = vs.resample_mono_f32(samples, sr, sample_rate)
            sr = sample_rate
        if style["gain_db"] != 0.0 and samples.size:
            samples = samples * float(10.0 ** (style["gain_db"] / 20.0))
        scene_out = out_dir / f"{sid}.wav"
        scene_out.write_bytes(vs.encode_wav_bytes(samples, sr, wav_bits=wav_bits, peak_ceiling_dbfs=float(q["peak_ceiling_dbfs"])))
        dur = len(samples) / float(sample_rate)
        timeline_scenes.append({
            "id": sid,
            "title": sc.get("title", sid),
            "text": raw_txt,
            "speed": style["speed"],
            "effect_preset": style["effect_preset"],
            "tier": style["tier"],
            "clip_path": f"{out_dir.name}/{sid}.wav",
            "duration_sec": round(dur, 3),
            "start_time_sec": round(cur_t, 3),
            "end_time_sec": round(cur_t + dur, 3),
        })
        merged_parts.append(samples)
        cur_t += dur
        if idx < len(scenes) - 1:
            merged_parts.append(np.zeros(int(pause_sec * sample_rate), dtype=np.float32))
            cur_t += pause_sec

    master_arr = np.concatenate(merged_parts) if merged_parts else np.zeros(0, dtype=np.float32)
    master_wav = out_dir / "narration-full.wav"
    master_wav.write_bytes(vs.encode_wav_bytes(master_arr, sample_rate, wav_bits=wav_bits, peak_ceiling_dbfs=float(q["peak_ceiling_dbfs"])))
    timeline = {
        "voice": voice,
        "preset": args.preset,
        "quality": args.quality,
        "wav_bits": wav_bits,
        "engine": f"voicestudio:{spec['api']['engine']}:{spec['api']['model_id']}",
        "total_duration_sec": round(len(master_arr) / float(sample_rate), 3),
        "scenes": timeline_scenes,
    }
    (out_dir / "timeline.json").write_text(json.dumps(timeline, indent=2), encoding="utf-8")
    if not args.keep_loaded:
        vs._http_json(f"{base_url}/system/flush-memory?unload_model=true", method="POST")
    print(json.dumps({"out_dir": str(out_dir), "timeline": str(out_dir / "timeline.json"), "duration_sec": timeline["total_duration_sec"]}, indent=2))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="VoiceStudio Mythical Storytelling Synthesizer")
    ap.add_argument("--spec", type=Path, default=vs.DEFAULT_SPEC_PATH, help="Preset JSON spec path")
    ap.add_argument("--list-presets", action="store_true", help="Print saved presets and quality tiers")
    ap.add_argument("--text", type=str, default=None, help="Inline text to synthesize")
    ap.add_argument("--text-file", type=Path, default=None, help="UTF-8 text file to synthesize")
    ap.add_argument("--narration", type=Path, default=None, help="Project src/narration.json file")
    ap.add_argument("--out", type=Path, default=None, help="Output WAV file (or prefix when split)")
    ap.add_argument("--out-dir", type=Path, default=None, help="Output directory when using --narration")
    ap.add_argument("--preset", choices=["warm", "cinematic", "dynamic"], default="dynamic", help="Storytelling preset")
    ap.add_argument("--quality", choices=["standard", "high", "master"], default="high", help="WAV bit depth & chunk quality")
    ap.add_argument("--bits", choices=["16", "24", "32"], default=None, help="Explicit bit depth override")
    ap.add_argument("--voice", type=str, default=None, help="Kokoro voice override (default am_onyx)")
    ap.add_argument("--language", type=str, default=None, help="Language label override")
    ap.add_argument("--speed", type=float, default=None, help="Speed override (or dynamic baseline scaler)")
    ap.add_argument("--effect-preset", type=str, default=None, help="Explicit VoiceStudio DSP preset override")
    ap.add_argument("--seed", type=int, default=None, help="Seed override (default 42)")
    ap.add_argument("--split-chapters", type=int, default=None, help="Split multi-chapter text every N chapters")
    ap.add_argument("--work-dir", type=Path, default=None, help="Optional chunk cache directory for resumable runs")
    ap.add_argument("--url", type=str, default=None, help="VoiceStudio base URL override")
    ap.add_argument("--model", type=str, default=None, help="Override VoiceStudio model_id (e.g. kokoro or voxcpm2; --use-host-default picks from host profile)")
    ap.add_argument("--use-host-default", action="store_true", help="Select VoiceStudio model from specs/host-profiles.json (kokoro on 8 GB, voxcpm2 on 16 GB)")
    ap.add_argument("--profile-id", type=str, default=None, help="VoiceStudio profile_id (when using voxcpm2)")
    ap.add_argument("--instruct", type=str, default=None, help="VoiceStudio voice instruction (when using voxcpm2)")
    ap.add_argument("--no-ipa", action="store_true", help="Disable Sanskrit/Indian IPA lexicon")
    ap.add_argument("--prepare-only", action="store_true", help="Print synthesis plan without calling VoiceStudio")
    ap.add_argument("--keep-loaded", action="store_true", help="Keep model loaded in memory after completion")
    args = ap.parse_args()

    spec = vs.load_spec(args.spec)
    if args.use_host_default and not args.model:
        host_tts = hostprofile.default_tts_config()
        spec = json.loads(json.dumps(spec))
        spec["api"]["engine"] = host_tts.get("engine", spec["api"]["engine"])
        spec["api"]["model_id"] = host_tts.get("model_id", spec["api"]["model_id"])
        spec["api"]["model_repo"] = host_tts.get("model_repo", spec["api"].get("model_repo"))
    elif args.model:
        spec = json.loads(json.dumps(spec))
        spec["api"]["model_id"] = args.model
        if args.model == "voxcpm2":
            spec["api"]["model_repo"] = "mlx-community/VoxCPM2-8bit"
        elif args.model == "kokoro":
            spec["api"]["model_repo"] = "mlx-community/Kokoro-82M-bf16"
    if args.list_presets:
        print(json.dumps({
            "api": spec["api"],
            "presets": {k: {"label": v["label"], "mode": v["mode"]} for k, v in spec["presets"].items()},
            "quality_tiers": spec["quality_tiers"],
            "ipa_terms": len(spec.get("phonetics_ipa", {})),
        }, indent=2))
        return 0

    base_url = vs.resolve_base_url(spec, args.url)

    if args.narration:
        slug = args.narration.parent.parent.name or "voicestudio-narration"
        with heavy_lock("tts", slug=slug):
            return _synthesize_narration_json(args, spec, base_url)

    if args.text is not None:
        raw_text = args.text
    elif args.text_file is not None:
        raw_text = args.text_file.read_text(encoding="utf-8")
    else:
        ap.error("Provide --text, --text-file, --narration, or --list-presets")

    if not args.prepare_only and args.out is None:
        ap.error("--out is required unless --prepare-only is set")

    plan = vs.build_synthesis_plan(
        raw_text,
        spec,
        preset_name=args.preset,
        speed_override=args.speed,
        effect_override=args.effect_preset,
        use_ipa=not args.no_ipa,
        max_request_chars=int(spec["api"].get("max_request_chars", 2000)),
        split_chapters_per_part=args.split_chapters,
    )

    if args.prepare_only:
        preview = {
            "preset": args.preset,
            "quality": args.quality,
            "parts": [
                {
                    "part_idx": p["part_idx"],
                    "requests": len(p["requests"]),
                    "tiers": [r["tier"] for r in p["requests"]],
                    "speeds": [r["speed"] for r in p["requests"]],
                    "effects": [r["effect_preset"] for r in p["requests"]],
                }
                for p in plan
            ],
        }
        print(json.dumps(preview, indent=2))
        return 0

    out_paths = _output_paths(args.out, len(plan))
    slug = args.out.stem
    with heavy_lock("tts", slug=slug):
        report = vs.synthesize_plan(
            plan,
            out_paths,
            spec,
            base_url=base_url,
            quality_name=args.quality,
            bits_override=args.bits,
            voice_override=args.voice,
            language_override=args.language,
            seed_override=args.seed,
            work_dir=args.work_dir,
            flush_after=not args.keep_loaded,
            log_cb=lambda msg: print(msg, flush=True),
        )
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
