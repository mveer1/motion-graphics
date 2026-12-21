#!/usr/bin/env python3
"""Sinew sound identity: multi-mood BGM beds from assets/audio/bgm/ plus synthesized micro-SFX.

The legacy synthesized Dmaj7 pad (`bed()`) has been retired: background music now comes from
the curated CC0/CC-BY multi-mood library in `assets/audio/bgm/` (`playful`, `quiet`,
`warm-acoustic`, `lofi-chill`, `electronic`, `cinematic`), matched to exact duration via
FFmpeg crossfade looping and fades, and leveled against `audio/narration-full.wav`.
Micro-SFX remain synthesized deterministically (seeded numpy, mono 44.1 kHz).

Sound palette:
  bgm_bed  selected from `assets/audio/bgm/<mood>/` (`playful`, `quiet`, `warm-acoustic`, etc.),
           crossfade-looped/trimmed to duration and ducked under narration.
  spark    the sonic logo: two marimba-like notes a fifth apart (A5 then E6) with a shimmer tail.
  rep      a soft rubber thud for each lifted rep (concentric start).
  tick     a dry click for chart points and labels.
  pop      a rounded blip for badges and cards.
  stamp    a low thump plus a short paper burst for the myth stamp.
  swell    a filtered-noise rise into a scale dive (zoom), 0.9 s.
  pulse    a low heartbeat-like double thump for signal moments.

Usage (from a project script):
  import importlib.util
  spec = importlib.util.spec_from_file_location('sinew_sound', ROOT/'.claude/skills/fitness/scripts/sinew_sound.py')
  ss = importlib.util.module_from_spec(spec); spec.loader.exec_module(ss)
  ss.build(project_dir, duration=97.5, events=[(0.2, 'pop'), ...], mood='playful', bgm_track='menu-playful')
"""

from __future__ import annotations

import json
import subprocess
import wave
from pathlib import Path
from typing import Iterable, Optional, Sequence, Tuple

import numpy as np

SR = 44100
ROOT = Path(__file__).resolve().parents[4]
BGM_ROOT = ROOT / 'assets' / 'audio' / 'bgm'


def _t(sec: float) -> np.ndarray:
    return np.arange(int(sec * SR)) / SR


def _env(sec: float, attack: float = 0.004, decay: float = 0.2) -> np.ndarray:
    k = _t(sec)
    return np.minimum(k / max(attack, 1e-4), 1.0) * np.exp(-k / decay)


def _lowpass(x: np.ndarray, cutoff: float) -> np.ndarray:
    # one-pole low-pass; scipy when available, a plain loop otherwise
    a = np.exp(-2 * np.pi * cutoff / SR)
    try:
        from scipy.signal import lfilter
        return lfilter([1 - a], [1, -a], x)
    except ImportError:
        pass
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc = (1 - a) * v + a * acc
        y[i] = acc
    return y


def note(freq: float, sec: float, decay: float = 0.6, partials: Sequence[Tuple[float, float]] = ((1, 1), (4, 0.18), (10, 0.05))) -> np.ndarray:
    """A marimba-like struck note: fundamental plus inharmonic bar partials, fast decay on the highs."""
    k = _t(sec)
    out = np.zeros_like(k)
    for mult, amp in partials:
        out += amp * np.sin(2 * np.pi * freq * mult * k) * np.exp(-k / (decay / (1 + mult * 0.4)))
    return out * np.minimum(k / 0.002, 1)


# --------------------------------------------------------------------------- SFX palette
def sfx(kind: str, rng: np.random.Generator) -> np.ndarray:
    if kind == 'spark':
        a = note(880.0, 1.6, 0.9)
        b = note(1318.5, 1.6, 1.1)
        out = np.zeros(int(2.2 * SR))
        out[:len(a)] += a
        off = int(0.14 * SR)
        out[off:off + len(b)] += b * 0.9
        shimmer = rng.standard_normal(len(out)) * np.exp(-_t(len(out) / SR) / 0.5) * 0.02
        return out * 0.5 + _lowpass(shimmer, 6000)
    if kind == 'rep':
        k = _t(0.28)
        f = 60 + 50 * np.exp(-k / 0.03)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(0.28, 0.003, 0.07) * 0.9
    if kind == 'tick':
        n = rng.standard_normal(int(0.03 * SR))
        return _lowpass(n, 4500) * _env(0.03, 0.0005, 0.006) * 1.4
    if kind == 'pop':
        k = _t(0.16)
        f = 520 + 380 * np.exp(-k / 0.02)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(0.16, 0.002, 0.045) * 0.7
    if kind == 'stamp':
        k = _t(0.4)
        thump = np.sin(2 * np.pi * np.cumsum(55 + 90 * np.exp(-k / 0.02)) / SR) * _env(0.4, 0.002, 0.09)
        burst = _lowpass(rng.standard_normal(len(k)), 2500) * _env(0.4, 0.001, 0.03) * 0.6
        return (thump + burst) * 0.9
    if kind == 'swell':
        k = _t(0.9)
        n = rng.standard_normal(len(k))
        rise = (k / 0.9) ** 2
        return _lowpass(n, 1800) * rise * np.exp(-np.maximum(k - 0.82, 0) / 0.03) * 0.35
    if kind == 'pulse':
        one = np.sin(2 * np.pi * 48 * _t(0.18)) * _env(0.18, 0.003, 0.05)
        out = np.zeros(int(0.5 * SR))
        out[:len(one)] += one
        off = int(0.2 * SR)
        out[off:off + len(one)] += one * 0.7
        return out
    raise ValueError(f'unknown sfx kind {kind!r}')


# --------------------------------------------------------------------------- BGM catalog (retired old synth bed)
def bed(*_args, **_kwargs) -> np.ndarray:
    raise RuntimeError(
        'The synthesized Dmaj7 Sinew bed is retired. Use build(..., mood=..., bgm_track=...) '
        'or assets/audio/bgm/ via scripts/sfx-openverse.py / .claude/skills/bg-music/.'
    )


def bgm_catalog() -> list[dict]:
    cat_path = BGM_ROOT / 'catalog.json'
    if not cat_path.exists():
        raise FileNotFoundError(f'BGM catalog missing at {cat_path}')
    return json.loads(cat_path.read_text()).get('tracks', [])


def pick_bgm(mood: str = 'playful', track: Optional[str] = None) -> dict:
    tracks = bgm_catalog()
    if track:
        for tr in tracks:
            if tr.get('id') == track or tr.get('file') == track:
                return tr
        raise KeyError(f'Unknown BGM track {track!r} in {BGM_ROOT / "catalog.json"}')
    for tr in tracks:
        if tr.get('mood') == mood:
            return tr
    raise KeyError(f'No BGM tracks found for mood {mood!r} in {BGM_ROOT / "catalog.json"}')


def lufs_of(path: Path) -> float:
    """Measure true EBU R128 integrated loudness (LUFS) via FFmpeg ebur128."""
    import re
    res = subprocess.run(
        ['ffmpeg', '-hide_banner', '-i', str(path), '-af', 'ebur128=peak=true', '-f', 'null', '-'],
        capture_output=True, text=True
    ).stderr
    m = re.findall(r'I:\s+(-?\d+\.?\d*)\s+LUFS', res)
    if not m:
        mono, _ = read_wav(path)
        return rms_db(mono, 0.001)
    return float(m[-1])


def prepare_bgm(out_wav: Path, duration: float, target_rms_db: float,
                mood: str = 'playful', track: Optional[str] = None,
                bed_file: Optional[Path] = None, crossfade: float = 1.5,
                fade_in: float = 0.8, fade_out: float = 1.5,
                target_lufs: Optional[float] = None) -> dict:
    """Loop/trim and LUFS-match a curated BGM track into 48kHz stereo PCM WAV (no alimiter auto-makeup)."""
    meta = {'id': 'custom', 'title': 'Custom bed', 'creator': 'Unknown', 'license': 'Verified'}
    src_path = Path(bed_file) if bed_file else None
    if src_path is None:
        meta = pick_bgm(mood=mood, track=track)
        src_path = BGM_ROOT / meta['file']
    if not src_path.exists():
        raise FileNotFoundError(f'BGM file missing: {src_path}')
    src_dur = float(subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_entries', 'format=duration',
        '-of', 'default=nw=1:nk=1', str(src_path)
    ], text=True).strip())
    # Concatenate with equal-power acrossfade (qsin) so loop seams never dip
    step = max(2.0, src_dur - crossfade)
    copies = 1
    while src_dur + (copies - 1) * step < duration + 1.0:
        copies += 1
    tmp_raw = out_wav.with_suffix('.raw.wav')
    cmd = ['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error']
    for _ in range(copies):
        cmd.extend(['-i', str(src_path)])
    if copies == 1:
        flt = f'[0:a]atrim=0:{duration:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d={fade_in:.2f},afade=t=out:st={max(0.0, duration - fade_out):.3f}:d={fade_out:.2f}[out]'
    else:
        chains = []
        prev = '[0:a]'
        for idx in range(1, copies):
            lbl = f'[m{idx}]'
            chains.append(f'{prev}[{idx}:a]acrossfade=d={crossfade:.2f}:c1=qsin:c2=qsin{lbl}')
            prev = lbl
        chains.append(
            f'{prev}atrim=0:{duration:.3f},asetpts=PTS-STARTPTS,'
            f'afade=t=in:st=0:d={fade_in:.2f},afade=t=out:st={max(0.0, duration - fade_out):.3f}:d={fade_out:.2f}[out]'
        )
        flt = ';'.join(chains)
    cmd.extend(['-filter_complex', flt, '-map', '[out]', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', str(tmp_raw)])
    subprocess.run(cmd, check=True)
    # Level using true EBU R128 integrated LUFS (or mono RMS fallback), with alimiter level=disabled
    # so FFmpeg does NOT apply +6 dB automatic makeup gain.
    if target_lufs is not None:
        gain_db = target_lufs - lufs_of(tmp_raw)
    else:
        raw_mono, _ = read_wav(tmp_raw)
        gain_db = target_rms_db - rms_db(raw_mono, 0.001)
    subprocess.run([
        'ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-i', str(tmp_raw),
        '-af', f'volume={gain_db:.2f}dB,alimiter=limit=-6dB:level=disabled',
        '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', str(out_wav)
    ], check=True)
    tmp_raw.unlink(missing_ok=True)
    leveled, _ = read_wav(out_wav)
    return {
        'bgm_id': meta.get('id'),
        'bgm_title': meta.get('title'),
        'bgm_creator': meta.get('creator'),
        'bgm_license': meta.get('license'),
        'bgm_rms_db': round(rms_db(leveled, 0.0), 1),
        'bgm_lufs': round(lufs_of(out_wav), 1),
    }


# --------------------------------------------------------------------------- io and levels
def read_wav(path: Path) -> Tuple[np.ndarray, int]:
    with wave.open(str(path), 'rb') as w:
        sr = w.getframerate()
        ch = w.getnchannels()
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0
    if ch > 1:
        data = data.reshape(-1, ch).mean(axis=1)
    return data, sr


def write_wav(path: Path, x: np.ndarray) -> None:
    x = np.clip(x, -1, 1)
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def rms_db(x: np.ndarray, gate: float = 0.01) -> float:
    v = x[np.abs(x) > gate]
    if not len(v):
        v = x
    return 20 * np.log10(np.sqrt(np.mean(v ** 2)) + 1e-12)


def build(project_dir: Path, duration: float, events: Iterable[Tuple[float, str]],
          sections: Optional[Sequence[Tuple[float, str]]] = None,
          bed_under_voice_db: float = 22.0, sfx_peak: float = 0.16, seed: int = 11,
          gains: Optional[dict] = None, mood: str = 'playful',
          bgm_track: Optional[str] = None, bed_file: Optional[Path] = None,
          fade_out: float = 1.5) -> dict:
    """Write audio/bgm.wav (from assets/audio/bgm/, LUFS-leveled below narration) and audio/sfx-track.wav."""
    project_dir = Path(project_dir)
    rng = np.random.default_rng(seed)
    narr_path = project_dir / 'audio' / 'narration-full.wav'
    voice, _ = read_wav(narr_path)
    v_db = rms_db(voice)
    v_lufs = lufs_of(narr_path)
    bgm_info = prepare_bgm(
        project_dir / 'audio' / 'bgm.wav', duration=duration,
        target_rms_db=v_db - bed_under_voice_db,
        target_lufs=v_lufs - bed_under_voice_db,
        mood=mood, track=bgm_track, bed_file=bed_file, fade_out=fade_out,
    )
    n = int(duration * SR)
    track = np.zeros(n)
    g = {'spark': 1.0, 'rep': 0.8, 'tick': 0.5, 'pop': 0.7, 'stamp': 1.0, 'swell': 0.8, 'pulse': 0.8}
    g.update(gains or {})
    count = 0
    for t0, kind in sorted(events):
        s = sfx(kind, rng) * g.get(kind, 1.0)
        i = int(t0 * SR)
        if i >= n:
            continue
        seg = s[: n - i]
        track[i:i + len(seg)] += seg
        count += 1
    peak = np.max(np.abs(track)) or 1.0
    track *= sfx_peak / peak
    write_wav(project_dir / 'audio' / 'sfx-track.wav', track)
    return {
        'voice_rms_db': round(v_db, 1),
        'voice_lufs': round(v_lufs, 1),
        'bgm_rms_db': bgm_info['bgm_rms_db'],
        'bgm_lufs': bgm_info['bgm_lufs'],
        'bgm_delta_lu': round(v_lufs - bgm_info['bgm_lufs'], 1),
        'bgm_track': bgm_info['bgm_id'],
        'bgm_license': bgm_info['bgm_license'],
        'sfx_events': count,
        'sfx_peak': sfx_peak,
    }
