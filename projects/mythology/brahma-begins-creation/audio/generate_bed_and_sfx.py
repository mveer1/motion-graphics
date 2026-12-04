#!/usr/bin/env python3
"""Generate deterministic tanpura-inspired ambient bed (audio/bed.wav) and word-locked tactile
SFX choreography track (audio/sfx-track.wav) matching `Brahma Begins Creation` (94.82s).

Mix design calibrated for `studio.py build` FFmpeg mux (`music` volume=0.6, `sfx` volume=0.85,
final loudnorm -16 LUFS):
  - `audio/bed.wav` renders around -25 dBFS RMS (~ -29 dB after 0.6x gain, >13 dB softly below
    narration), ducking slightly inside speech phrases and holding near silence before `ta-pa`.
  - `audio/sfx-track.wav` provides tactile wood/parchment, droplet, gold shimmer, compass ticks,
    and pure bronze temple bell strikes at dramatic epiphany moments (zero transition whooshes).
"""
from __future__ import annotations

import json
import math
import wave
from pathlib import Path

import numpy as np

PROJECT_DIR = Path(__file__).resolve().parents[1]
AUDIO_DIR = PROJECT_DIR / "audio"
TIMELINE_PATH = AUDIO_DIR / "timeline.json"
NARRATION_PATH = AUDIO_DIR / "narration-full.wav"

SR = 48000
SEED = 108


def write_pcm16_mono(path: Path, samples: np.ndarray, sr: int = SR) -> None:
    arr = np.asarray(samples, dtype=np.float64)
    arr = np.nan_to_num(arr, nan=0.0, posinf=0.0, neginf=0.0)
    pcm = np.clip(np.round(arr * 32767.0), -32768, 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


def one_pole_lp(x: np.ndarray, cutoff_hz: float, sr: int = SR) -> np.ndarray:
    rc = 1.0 / (2.0 * math.pi * cutoff_hz)
    dt = 1.0 / sr
    alpha = dt / (rc + dt)
    out = np.empty_like(x)
    y = 0.0
    for i in range(len(x)):
        y += alpha * (x[i] - y)
        out[i] = y
    return out


def rms_db(x: np.ndarray) -> float:
    rms = float(np.sqrt(np.mean(np.square(x)) + 1e-18))
    return 20.0 * math.log10(max(rms, 1e-9))


def add_at(buf: np.ndarray, t_sec: float, sig: np.ndarray, gain: float = 1.0) -> None:
    idx = int(round(t_sec * SR))
    if idx >= len(buf) or idx + len(sig) <= 0:
        return
    src_start = max(0, -idx)
    dst_start = max(0, idx)
    n = min(len(sig) - src_start, len(buf) - dst_start)
    if n > 0:
        buf[dst_start : dst_start + n] += gain * sig[src_start : src_start + n]


def tanpura_string(freq: float, dur: float, offset_phase: float = 0.0, brightness: float = 1.0) -> np.ndarray:
    """Single slow-decaying tanpura pluck with warm jivari overtone shimmer."""
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    # Smooth soft attack (85ms) prevents harsh click; gentle exponential tail (~4.2s)
    env = (1.0 - np.exp(-t / 0.085)) * np.exp(-t / 2.6)
    sig = np.zeros(n, dtype=np.float64)
    partials = [
        (1.0, 0.55),
        (2.0, 0.30 * brightness),
        (3.0, 0.16 * brightness),
        (4.0, 0.09 * brightness),
        (5.0, 0.05 * brightness),
        (6.0, 0.025 * brightness),
    ]
    for mult, amp in partials:
        f_p = freq * mult * (1.0 + 0.0018 * np.sin(2.0 * math.pi * 0.45 * t + offset_phase))
        # Delayed bridge harmonic bloom characteristic of jivari
        partial_env = np.power(env, 0.7 + 0.18 * mult)
        sig += amp * partial_env * np.sin(2.0 * math.pi * np.cumsum(f_p) / SR + offset_phase * mult)
    return sig


def build_tanpura_bed(total_sec: float, speech_spans: list[tuple[float, float]]) -> np.ndarray:
    n_tot = int(round(total_sec * SR))
    t_all = np.arange(n_tot, dtype=np.float64) / SR
    bed = np.zeros(n_tot, dtype=np.float64)
    rng = np.random.default_rng(SEED)

    # D2=73.42, A2=110.00, D3=146.83 (Kharaj-Pancham tuning warmth)
    # 4-string cycle every 3.4s: Pa(110) -> Sa'(146.83) -> Sa'(146.83) -> Sa(73.42)
    cycle = 3.4
    notes = [(0.0, 110.0, 0.75), (0.85, 146.83, 0.85), (1.70, 146.83, 0.80), (2.55, 73.42, 1.00)]
    c_start = 0.0
    cycle_idx = 0
    while c_start < total_sec - 0.3:
        for off, freq, bright in notes:
            ts = c_start + off
            if ts < total_sec - 0.4:
                seg = tanpura_string(freq, dur=min(5.2, total_sec - ts + 0.4), offset_phase=(cycle_idx * 0.6 + off), brightness=bright)
                add_at(bed, ts, seg, gain=0.14)
        c_start += cycle
        cycle_idx += 1

    # Continuous velvety low sub/cello sustain pad (D2 + A2 + D3 sinusoidal shimmer)
    sub_pad = (
        0.16 * np.sin(2.0 * math.pi * 73.42 * t_all)
        + 0.10 * np.sin(2.0 * math.pi * 110.00 * t_all + 0.8)
        + 0.06 * np.sin(2.0 * math.pi * 146.83 * t_all + 1.6)
    )
    bed += sub_pad

    # Ethereal deep primordial water flow breath (ultra-low filtered seeded noise ~150 Hz)
    raw_noise = rng.normal(0.0, 1.0, n_tot)
    water = one_pole_lp(one_pole_lp(raw_noise, 210.0), 140.0)
    water *= 0.035 * (0.75 + 0.25 * np.sin(2.0 * math.pi * 0.09 * t_all))
    bed += water

    # Narrative Arc Energy Envelope:
    # Quiet ambient drop inside s6 descent-into-stillness (65.0..69.1s), warm uplift at s7 (72.2..84.0s)
    arc = np.ones(n_tot, dtype=np.float64)
    # Soft pre-tapa hush right around 65.5..69.1s
    hush_mask = np.exp(-0.5 * ((t_all - 67.3) / 1.45) ** 2)
    arc *= 1.0 - 0.58 * hush_mask
    # Sunlit expansion lift in Three Worlds s7
    uplift_mask = np.exp(-0.5 * ((t_all - 79.0) / 4.8) ** 2)
    arc *= 1.0 + 0.25 * uplift_mask

    # Gentle pocket-ducking (~2.2 dB) whenever narrator is speaking so diction stays ultra crisp
    speech_env = np.zeros(n_tot, dtype=np.float64)
    for st, en in speech_spans:
        i0 = max(0, int(round((st - 0.12) * SR)))
        i1 = min(n_tot, int(round((en + 0.15) * SR)))
        speech_env[i0:i1] = 1.0
    speech_smooth = one_pole_lp(speech_env, 3.5)
    arc *= 1.0 - 0.22 * speech_smooth

    # Intro swell (0 -> 1.1s) and smooth tail fadeout (last 2.2s)
    fade_in = np.clip(t_all / 1.1, 0.0, 1.0)
    fade_out = np.clip((total_sec - t_all) / 2.2, 0.0, 1.0)
    bed *= arc * fade_in * fade_out

    # Normalize exactly to -24.8 dBFS so after `studio.py` 0.6x scale it lands around -29 dBFS
    cur_db = rms_db(bed)
    bed *= 10.0 ** ((-24.8 - cur_db) / 20.0)
    return bed


# --- Tactile Foley Synthesizers ------------------------------------------------
def sfx_wood_latch(dur: float = 0.28) -> np.ndarray:
    """Warm lacquered wood Kaavad door hinge/latch tap."""
    rng = np.random.default_rng(SEED + 1)
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    click = np.exp(-t / 0.014) * (0.65 * np.sin(2 * math.pi * 195 * t) + 0.35 * np.sin(2 * math.pi * 430 * t))
    creak = one_pole_lp(rng.normal(0.0, 0.18, n), 750.0) * np.exp(-t / 0.09)
    return (click + creak) * 0.45


def sfx_paper_place(dur: float = 0.16, seed_off: int = 10) -> np.ndarray:
    """Delicate soft handmade rag-paper brush placement."""
    rng = np.random.default_rng(SEED + seed_off)
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    env = np.sin(math.pi * np.clip(t / dur, 0.0, 1.0)) ** 1.6
    txt = rng.normal(0.0, 1.0, n)
    hi = txt - one_pole_lp(txt, 1400.0)
    lo_clean = one_pole_lp(hi, 5200.0)
    thump = 0.22 * np.exp(-t / 0.025) * np.sin(2 * math.pi * 125 * t)
    return (lo_clean * 0.38 * env) + thump


def sfx_droplet(freq_base: float = 680.0, dur: float = 0.14) -> np.ndarray:
    """Resonant organic water droplet rising chirp."""
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    f = freq_base * (1.0 + 1.15 * np.exp(-t / 0.03))
    env = np.exp(-t / 0.032) * np.clip(t / 0.004, 0.0, 1.0)
    return 0.42 * env * np.sin(2 * math.pi * np.cumsum(f) / SR)


def sfx_gold_shimmer(freq: float = 1174.66, dur: float = 0.65) -> np.ndarray:
    """Pure glassy crystalline gold-foil shimmer harmonic (never harsh)."""
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    env = np.clip(t / 0.04, 0.0, 1.0) * np.exp(-t / 0.22)
    sig = 0.55 * np.sin(2 * math.pi * freq * t) + 0.35 * np.sin(2 * math.pi * (freq * 1.498) * t) + 0.2 * np.sin(2 * math.pi * (freq * 2.003) * t)
    return 0.26 * env * sig


def sfx_temple_bell(freq: float = 293.66, dur: float = 3.8) -> np.ndarray:
    """Resonant hand-hammered Indian bronze meditation bell (D4)."""
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    attack = np.clip(t / 0.008, 0.0, 1.0)
    modes = [
        (1.000, 0.62, 1.65),
        (2.002, 0.28, 1.15),
        (2.756, 0.22, 0.85),
        (4.060, 0.12, 0.55),
        (5.404, 0.06, 0.35),
    ]
    sig = np.zeros(n, dtype=np.float64)
    for mult, amp, decay in modes:
        beat = 1.0 + 0.04 * np.sin(2 * math.pi * 1.4 * t)
        sig += amp * np.exp(-t / decay) * beat * np.sin(2 * math.pi * (freq * mult) * t)
    return 0.52 * attack * sig


def sfx_micro_tick(freq: float = 520.0) -> np.ndarray:
    """Ultra-crisp soft compass / bead tactile micro-click."""
    n = int(round(0.065 * SR))
    t = np.arange(n, dtype=np.float64) / SR
    return 0.24 * np.exp(-t / 0.011) * np.sin(2 * math.pi * freq * t)


def build_sfx_track(total_sec: float) -> np.ndarray:
    n_tot = int(round(total_sec * SR))
    sfx = np.zeros(n_tot, dtype=np.float64)

    # s1: Invocation — subtle parchment land + wooden Kaavad shrine doors latch
    add_at(sfx, 0.14, sfx_paper_place(0.18, 1), gain=0.65)
    add_at(sfx, 1.85, sfx_wood_latch(0.32), gain=0.95)
    add_at(sfx, 2.35, sfx_droplet(392.0, 0.18), gain=0.45)

    # s2: Three Gunas — ceramic/rag-paper node placements matching progress steps
    add_at(sfx, 10.35, sfx_paper_place(0.16, 2), gain=0.60)
    add_at(sfx, 15.72, sfx_micro_tick(440.0), gain=0.65)  # Sattva
    add_at(sfx, 16.82, sfx_micro_tick(523.25), gain=0.65)  # Rajas
    add_at(sfx, 18.27, sfx_micro_tick(392.0), gain=0.65)  # Tamas
    add_at(sfx, 20.30, sfx_gold_shimmer(587.33, 0.70), gain=0.60)  # 5 elements coalesce

    # s3: Brahmanda Cosmic Egg — golden glint & gentle water swell
    add_at(sfx, 22.37, sfx_temple_bell(220.0, 1.8), gain=0.35)
    add_at(sfx, 26.80, sfx_gold_shimmer(880.0, 0.85), gain=0.72)

    # s4: Narayana & Navel Lotus — soft cosmic chime & emerging lotus droplets
    add_at(sfx, 33.72, sfx_temple_bell(196.0, 2.2), gain=0.32)
    add_at(sfx, 40.87, sfx_droplet(480.0, 0.16), gain=0.55)
    add_at(sfx, 41.35, sfx_droplet(620.0, 0.16), gain=0.55)
    add_at(sfx, 42.35, sfx_gold_shimmer(784.0, 0.75), gain=0.68)  # Corolla blooms
    add_at(sfx, 42.90, sfx_gold_shimmer(1174.66, 0.65), gain=0.55)  # Brahma seated

    # s5: Four Faces compass sweep — quiet cardinal ticks inside pauses
    add_at(sfx, 48.87, sfx_micro_tick(587.33), gain=0.60)
    add_at(sfx, 49.65, sfx_micro_tick(659.25), gain=0.60)
    add_at(sfx, 50.42, sfx_micro_tick(587.33), gain=0.58)
    add_at(sfx, 51.52, sfx_micro_tick(523.25), gain=0.58)
    add_at(sfx, 55.75, sfx_paper_place(0.15, 7), gain=0.45)

    # s6: 100 Years & 'Ta-pa' epiphany — subtle abyss pulse, then crystal bronze bell on TA-PA
    add_at(sfx, 58.74, sfx_paper_place(0.18, 8), gain=0.50)
    add_at(sfx, 60.87, sfx_micro_tick(330.0), gain=0.40)
    add_at(sfx, 61.90, sfx_micro_tick(349.23), gain=0.35)
    add_at(sfx, 63.00, sfx_micro_tick(392.0), gain=0.32)
    # Dramatic TA · PA turn after 65.86..69.0 silence hold!
    add_at(sfx, 69.14, sfx_temple_bell(293.66, 3.8), gain=0.82)
    add_at(sfx, 70.32, sfx_gold_shimmer(880.0, 0.90), gain=0.55)  # Chest heart-lotus opens

    # s7: Three Worlds & Historical Plates — crisp paper settle + ascending harmonic Triad (D4, F#4, A4)
    add_at(sfx, 72.24, sfx_paper_place(0.16, 11), gain=0.65)
    add_at(sfx, 74.07, sfx_gold_shimmer(587.33, 0.65), gain=0.52)   # Bhu
    add_at(sfx, 75.52, sfx_gold_shimmer(739.99, 0.65), gain=0.52)   # Bhuvar
    add_at(sfx, 77.32, sfx_gold_shimmer(880.00, 0.75), gain=0.55)   # Svar
    for k, dt in enumerate((78.9, 79.7, 80.5, 81.4, 82.3)):
        add_at(sfx, dt, sfx_droplet(740.0 + k * 75, 0.12), gain=0.30)  # Blossom shimmer

    # s8: Closing Mirror & Lamp — serene closing temple bell fade
    add_at(sfx, 86.86, sfx_paper_place(0.16, 15), gain=0.55)
    add_at(sfx, 89.82, sfx_paper_place(0.15, 16), gain=0.45)
    add_at(sfx, 91.40, sfx_temple_bell(293.66, 3.3), gain=0.58)

    # Safety clamp + normalize peak <= -6.0 dBFS so mixed `sfx-track.wav` never distorts
    peak = float(np.max(np.abs(sfx)) + 1e-12)
    if peak > 0.45:
        sfx *= 0.45 / peak
    return sfx


def main() -> int:
    tl = json.loads(TIMELINE_PATH.read_text(encoding="utf-8"))
    proj = json.loads((PROJECT_DIR / "project.json").read_text(encoding="utf-8"))
    total_sec = float(proj["duration_sec"])
    speech_spans = [(float(s["speech_start_sec"]), float(s["speech_end_sec"])) for s in tl["scenes"]]

    bed = build_tanpura_bed(total_sec, speech_spans)
    sfx = build_sfx_track(total_sec)

    bed_path = AUDIO_DIR / "bed.wav"
    sfx_path = AUDIO_DIR / "sfx-track.wav"
    write_pcm16_mono(bed_path, bed, SR)
    write_pcm16_mono(sfx_path, sfx, SR)

    print(f"Wrote {bed_path.name}: {len(bed)/SR:.2f}s @ {SR} Hz, RMS {rms_db(bed):.1f} dBFS, peak {20*math.log10(max(np.max(np.abs(bed)),1e-9)):.1f} dBFS")
    print(f"Wrote {sfx_path.name}: {len(sfx)/SR:.2f}s @ {SR} Hz, RMS {rms_db(sfx):.1f} dBFS, peak {20*math.log10(max(np.max(np.abs(sfx)),1e-9)):.1f} dBFS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
