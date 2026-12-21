#!/usr/bin/env python3
"""Apply a subtle deeper + warmer voice DSP chain and re-mux all Gym 101 videos.

Preserves exact video streams (-c:v copy), exact caption/word timing (0 ms cumulative drift),
original VoiceStudio backups (audio/history/pre-warm-voice/narration-full.wav),
and the verified MGL-011 BGM-below-voice mix (-16.0 LUFS constant linear gain, no dynamic loudnorm).

Usage:
  python3.12 projects/fitness/series-gym-101/warm_voice.py
  python3.12 projects/fitness/series-gym-101/warm_voice.py --semitones -2.0 --warm-db 2.8
  python3.12 projects/fitness/series-gym-101/warm_voice.py --slugs calf-training-ranked
  python3.12 projects/fitness/series-gym-101/warm_voice.py --restore
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import time
import wave
from pathlib import Path
from typing import Dict, List, Optional, Tuple

SERIES_DIR = Path(__file__).resolve().parent
DEFAULT_SLUGS = [
    "calf-training-ranked",
    "quads-training-guide",
    "back-training-guide",
    "hamstrings-training-guide",
    "chest-training-guide",
    "shoulder-training-guide",
    "triceps-training-ranked",
    "biceps-curls-rated",
]


def run(cmd: List[str], capture: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd,
        stdin=subprocess.DEVNULL,
        text=True,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
        check=True,
    )


def wav_info(path: Path) -> Tuple[int, int, float]:
    import soundfile as sf

    info = sf.info(str(path))
    return info.samplerate, info.channels, float(info.duration)


def ebur128_summary(path: Path, extra_af: str = "") -> Dict[str, Optional[float]]:
    af = f"{extra_af},ebur128=peak=true" if extra_af else "ebur128=peak=true"
    p = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", af, "-f", "null", "-"],
        stdin=subprocess.DEVNULL,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    tail = p.stderr.split("Summary:")[-1] if "Summary:" in p.stderr else p.stderr

    def grab(pat: str) -> Optional[float]:
        m = re.search(pat, tail)
        return float(m.group(1)) if m else None

    return {
        "I": grab(r"I:\s*(-?[0-9.]+)\s*LUFS"),
        "LRA": grab(r"LRA:\s*(-?[0-9.]+)\s*LU"),
        "TP": grab(r"Peak:\s*(-?[0-9.]+)\s*dBFS"),
    }


def segment_lufs(path: Path, start: float, end: float) -> Optional[float]:
    if end <= start + 0.1:
        return None
    p = subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-nostats",
            "-ss", f"{start:.3f}", "-to", f"{end:.3f}",
            "-i", str(path), "-af", "ebur128=framelog=verbose", "-f", "null", "-",
        ],
        stdin=subprocess.DEVNULL,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    tail = p.stderr.split("Summary:")[-1] if "Summary:" in p.stderr else p.stderr
    m = re.search(r"I:\s*(-?[0-9.]+)\s*LUFS", tail)
    return float(m.group(1)) if m else None


def measure_sync_drift_ms(ref_wav: Path, proc_wav: Path, check_times: List[float], win_sec: float = 8.0) -> Dict[str, float]:
    """Compare RMS envelope lag at start/mid/end to verify caption sync stays locked."""
    import numpy as np  # lazy import so --help stays fast
    import soundfile as sf

    def read_mono_env(path: Path, t0: float, dur: float, hop_ms: float = 5.0):
        info = sf.info(str(path))
        sr = info.samplerate
        s0 = max(0, int(t0 * sr))
        nf = int(dur * sr)
        x, _ = sf.read(str(path), start=s0, frames=nf, dtype="float32")
        if x.ndim > 1:
            x = x.mean(axis=1)
        hop = max(1, int(sr * hop_ms / 1000.0))
        n = len(x) // hop
        if n < 20:
            return np.zeros(0, dtype="float32"), hop_ms
        env = np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1))
        env = env - env.mean()
        return env, hop_ms

    out: Dict[str, float] = {}
    for t0 in check_times:
        e1, hop_ms = read_mono_env(ref_wav, t0, win_sec)
        e2, _ = read_mono_env(proc_wav, t0, win_sec)
        n = min(len(e1), len(e2))
        if n < 40:
            continue
        e1, e2 = e1[:n], e2[:n]
        corr = np.correlate(e2, e1, mode="full")
        max_lag = int(120.0 / hop_ms)  # +/- 120 ms search window
        mid = n - 1
        sl = corr[mid - max_lag : mid + max_lag + 1]
        lag_bins = int(np.argmax(sl)) - max_lag
        out[f"{t0:.1f}s"] = round(lag_bins * hop_ms, 1)
    return out


def build_voice_filter(
    in_sr: int,
    semitones: float,
    warm_hz: float,
    warm_db: float,
    mud_hz: float,
    mud_db: float,
    pres_hz: float,
    pres_db: float,
    high_hz: float,
    high_db: float,
    highpass_hz: float,
    tempo_trim: float = 1.0,
) -> str:
    ratio = 2.0 ** (semitones / 12.0)
    atempo = (1.0 / ratio) * tempo_trim
    if not (0.5 <= atempo <= 2.0):
        raise ValueError(f"atempo={atempo:.4f} out of FFmpeg single-stage range [0.5, 2.0] for semitones={semitones}")
    # Keep -3 dB headroom ahead of EQ/pitch chain so nothing clips prior to linear loudness matching.
    parts = [
        "volume=-3.0dB",
        f"highpass=f={highpass_hz:.1f}:poles=2",
        f"asetrate={in_sr * ratio:.4f}",
        "aresample=48000",
        f"atempo={atempo:.7f}",
        f"equalizer=f={warm_hz:.1f}:t=q:w=0.85:g={warm_db:.2f}",
        f"equalizer=f={mud_hz:.1f}:t=q:w=1.4:g={mud_db:.2f}",
        f"equalizer=f={pres_hz:.1f}:t=q:w=1.2:g={pres_db:.2f}",
        f"highshelf=f={high_hz:.1f}:t=q:w=0.7:g={high_db:.2f}",
    ]
    return ",".join(parts)


def process_voice(src_wav: Path, dst_wav: Path, args: argparse.Namespace) -> Dict:
    in_sr, _in_ch, in_dur = wav_info(src_wav)
    orig_eb = ebur128_summary(src_wav, "aformat=sample_rates=48000:channel_layouts=stereo")
    orig_lufs = orig_eb["I"] if orig_eb["I"] is not None else -17.0

    tmp_raw = dst_wav.with_suffix(".raw.tmp.wav")
    tmp_out = dst_wav.with_suffix(".tmp.wav")

    # Pass 1: apply pitch + warmth DSP at 48 kHz mono float32
    af1 = build_voice_filter(
        in_sr=in_sr,
        semitones=args.semitones,
        warm_hz=args.warm_hz,
        warm_db=args.warm_db,
        mud_hz=args.mud_hz,
        mud_db=args.mud_db,
        pres_hz=args.pres_hz,
        pres_db=args.pres_db,
        high_hz=args.high_hz,
        high_db=args.high_db,
        highpass_hz=args.highpass_hz,
    )
    run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(src_wav),
        "-af", af1,
        "-c:a", "pcm_f32le", "-ar", "48000", "-ac", "1",
        str(tmp_raw),
    ])

    _, _, raw_dur = wav_info(tmp_raw)
    # Correct any tiny WSOLA length drift (> 10 ms) so total duration matches the original stem closely.
    tempo_trim = raw_dur / in_dur if abs(raw_dur - in_dur) > 0.010 else 1.0
    if tempo_trim != 1.0:
        af1 = build_voice_filter(
            in_sr=in_sr,
            semitones=args.semitones,
            warm_hz=args.warm_hz,
            warm_db=args.warm_db,
            mud_hz=args.mud_hz,
            mud_db=args.mud_db,
            pres_hz=args.pres_hz,
            pres_db=args.pres_db,
            high_hz=args.high_hz,
            high_db=args.high_db,
            highpass_hz=args.highpass_hz,
            tempo_trim=tempo_trim,
        )
        run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(src_wav),
            "-af", af1,
            "-c:a", "pcm_f32le", "-ar", "48000", "-ac", "1",
            str(tmp_raw),
        ])

    # Pass 2: match integrated LUFS back to original VoiceStudio stem so BGM & SFX balances stay exact.
    raw_eb = ebur128_summary(tmp_raw, "aformat=sample_rates=48000:channel_layouts=stereo")
    raw_lufs = raw_eb["I"] if raw_eb["I"] is not None else orig_lufs
    gain_db = round(orig_lufs - raw_lufs, 2)
    af2 = (
        f"volume={gain_db:.2f}dB,"
        f"alimiter=limit=-1.0dB:attack=5:release=50:level=disabled,"
        f"apad,atrim=0:{in_dur:.6f},asetpts=PTS-STARTPTS"
    )
    run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(tmp_raw),
        "-af", af2,
        "-c:a", "pcm_s24le", "-ar", "48000", "-ac", "1",
        str(tmp_out),
    ])
    tmp_raw.unlink(missing_ok=True)
    tmp_out.replace(dst_wav)

    out_eb = ebur128_summary(dst_wav, "aformat=sample_rates=48000:channel_layouts=stereo")
    _, _, out_dur = wav_info(dst_wav)
    checks = [5.0, max(5.0, in_dur * 0.48), max(5.0, in_dur - 12.0)]
    drift = measure_sync_drift_ms(src_wav, dst_wav, checks)
    return {
        "in_sr": in_sr,
        "in_dur": round(in_dur, 4),
        "raw_dur_before_trim": round(raw_dur, 4),
        "tempo_trim": round(tempo_trim, 6),
        "out_dur": round(out_dur, 4),
        "orig_lufs": orig_lufs,
        "gain_match_db": gain_db,
        "out_lufs": out_eb["I"],
        "out_tp": out_eb["TP"],
        "sync_drift_ms": drift,
    }


def mux_copy_video(pdir: Path, dur: float, speech_end: float) -> Dict:
    """Re-mux processed narration with existing visuals.mp4 (-c:v copy), bgm.wav, and sfx-track.wav."""
    audio = pdir / "audio"
    narr = audio / "narration-full.wav"
    bgm = audio / "bgm.wav"
    sfx = audio / "sfx-track.wav"
    out_dir = pdir / "renders" / "landscape"
    visuals = out_dir / "visuals.mp4"
    mix_pre = out_dir / "_mix_pre.wav"
    final_tmp = out_dir / "final.partial.mp4"
    final_mp4 = out_dir / "final.mp4"

    for f in (mix_pre, final_tmp):
        f.unlink(missing_ok=True)

    fade_st = max(0.0, dur - 1.8)
    fc = (
        f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=1.0,apad[v];"
        f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.6,atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,afade=t=out:st={fade_st:.3f}:d=1.8[b];"
        f"[2:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.85,apad[s];"
        f"[v][b][s]amix=inputs=3:duration=longest:dropout_transition=2:normalize=0,atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[mix]"
    )
    run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(narr),
        "-stream_loop", "-1", "-i", str(bgm),
        "-i", str(sfx),
        "-filter_complex", fc,
        "-map", "[mix]",
        "-c:a", "pcm_f32le", "-ar", "48000", "-ac", "2",
        str(mix_pre),
    ])

    narr_eb = ebur128_summary(narr, "aformat=sample_rates=48000:channel_layouts=stereo")
    bgm_eb = ebur128_summary(bgm, "aformat=sample_rates=48000:channel_layouts=stereo,volume=0.6")
    delta_lu = round(narr_eb["I"] - bgm_eb["I"], 2) if (narr_eb["I"] is not None and bgm_eb["I"] is not None) else None

    pre_eb = ebur128_summary(mix_pre)
    in_i = pre_eb["I"] if pre_eb["I"] is not None else -16.0
    gain_db = round(-16.0 - in_i, 2)
    af2 = f"volume={gain_db:.2f}dB,alimiter=limit=-1.6dB:attack=5:release=60:level=disabled,aresample=48000"

    run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(visuals),
        "-i", str(mix_pre),
        "-map", "0:v:0", "-map", "1:a:0",
        "-af", af2,
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-ar", "48000",
        "-t", f"{dur:.3f}",
        "-movflags", "+faststart",
        str(final_tmp),
    ])
    mix_pre.unlink(missing_ok=True)
    final_tmp.replace(final_mp4)

    post_eb = ebur128_summary(final_mp4)
    tail_st = max(speech_end + 1.4, dur - 2.0)
    tail_lufs = segment_lufs(final_mp4, tail_st, dur - 0.3)

    pr = run([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration,size:stream=codec_type,codec_name,width,height,sample_rate,channels",
        "-of", "json", str(final_mp4),
    ], capture=True)
    info = json.loads(pr.stdout)
    vs = next(s for s in info["streams"] if s["codec_type"] == "video")
    aus = next(s for s in info["streams"] if s["codec_type"] == "audio")

    return {
        "final_mp4": str(final_mp4),
        "size_mb": round(int(info["format"]["size"]) / 1e6, 2),
        "duration": round(float(info["format"]["duration"]), 3),
        "video": f"{vs['codec_name']} {vs['width']}x{vs['height']}",
        "audio": f"{aus['codec_name']} {aus['sample_rate']}Hz {aus['channels']}ch",
        "gain_db": gain_db,
        "I": post_eb["I"],
        "TP": post_eb["TP"],
        "LRA": post_eb["LRA"],
        "bgm_under_voice_lu": delta_lu,
        "tail_lufs": tail_lufs,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Make Gym 101 narration slightly deeper and warmer and re-mux losslessly.")
    ap.add_argument("--slugs", nargs="*", default=DEFAULT_SLUGS)
    ap.add_argument("--semitones", type=float, default=-1.5, help="Pitch+formant shift in semitones (default: -1.5).")
    ap.add_argument("--warm-hz", type=float, default=155.0, help="Warmth body bell center Hz (default: 155).")
    ap.add_argument("--warm-db", type=float, default=2.5, help="Warmth body gain dB (default: 2.5).")
    ap.add_argument("--mud-hz", type=float, default=360.0, help="Boxiness cut center Hz (default: 360).")
    ap.add_argument("--mud-db", type=float, default=-1.2, help="Boxiness cut gain dB (default: -1.2).")
    ap.add_argument("--pres-hz", type=float, default=2800.0, help="Upper-mid softening Hz (default: 2800).")
    ap.add_argument("--pres-db", type=float, default=-0.5, help="Upper-mid softening dB (default: -0.5).")
    ap.add_argument("--high-hz", type=float, default=6000.0, help="High-shelf warmth corner Hz (default: 6000).")
    ap.add_argument("--high-db", type=float, default=-2.0, help="High-shelf gain dB (default: -2.0).")
    ap.add_argument("--highpass-hz", type=float, default=65.0, help="Tight sub-rumble high-pass Hz (default: 65).")
    ap.add_argument("--restore", action="store_true", help="Restore untouched VoiceStudio narration and re-mux.")
    args = ap.parse_args()

    t_all = time.time()
    mode = "RESTORE" if args.restore else f"WARM ({args.semitones:+.2f} st, +{args.warm_db:.1f}dB@{args.warm_hz:.0f}Hz, {args.high_db:+.1f}dB@{args.high_hz:.0f}Hz)"
    print(f"Mode: {mode} | videos: {len(args.slugs)}", flush=True)

    for i, slug in enumerate(args.slugs, 1):
        pdir = SERIES_DIR / slug
        audio = pdir / "audio"
        narr = audio / "narration-full.wav"
        backup_dir = audio / "history" / "pre-warm-voice"
        backup = backup_dir / "narration-full.wav"
        meta_path = audio / "warm-voice-meta.json"
        timing = json.loads((audio / "gym101-timing.json").read_text())
        dur = float(timing["duration"])
        speech_end = float(timing["speech_end"])

        t0 = time.time()
        if args.restore:
            if not backup.exists():
                print(f"[{i}/{len(args.slugs)}] SKIP {slug}: no backup at {backup}", flush=True)
                continue
            shutil.copy2(backup, narr)
            meta_path.unlink(missing_ok=True)
            mux = mux_copy_video(pdir, dur, speech_end)
            print(
                f"[{i}/{len(args.slugs)}] RESTORED {slug} ({time.time()-t0:.1f}s) | "
                f"I={mux['I']} TP={mux['TP']} LRA={mux['LRA']} bgm={mux['bgm_under_voice_lu']}LU tail={mux['tail_lufs']}",
                flush=True,
            )
            continue

        if not backup.exists():
            backup_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(narr, backup)

        dsp = process_voice(backup, narr, args)
        mux = mux_copy_video(pdir, dur, speech_end)
        meta = {
            "mode": "warm-voice",
            "params": {
                "semitones": args.semitones,
                "warm_hz": args.warm_hz,
                "warm_db": args.warm_db,
                "mud_hz": args.mud_hz,
                "mud_db": args.mud_db,
                "pres_hz": args.pres_hz,
                "pres_db": args.pres_db,
                "high_hz": args.high_hz,
                "high_db": args.high_db,
                "highpass_hz": args.highpass_hz,
            },
            "source_backup": str(backup.relative_to(pdir)),
            "dsp": dsp,
            "mux": mux,
        }
        meta_path.write_text(json.dumps(meta, indent=2) + "\n")

        max_drift = max((abs(v) for v in dsp["sync_drift_ms"].values()), default=0.0)
        print(
            f"[{i}/{len(args.slugs)}] DONE {slug} ({time.time()-t0:.1f}s) | "
            f"max_drift={max_drift:.1f}ms {dsp['sync_drift_ms']} | "
            f"I={mux['I']} TP={mux['TP']} LRA={mux['LRA']} bgm={mux['bgm_under_voice_lu']}LU "
            f"tail={mux['tail_lufs']} size={mux['size_mb']}MB",
            flush=True,
        )

    print(f"\nALL DONE in {time.time()-t_all:.1f}s.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
