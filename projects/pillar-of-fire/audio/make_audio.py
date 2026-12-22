"""Synthesised audio for pillar-of-fire: a dim tanpura-style drone bed and a cue-matched foley track.

Deterministic (seeded numpy), standard library + numpy only. Writes 48 kHz stereo 16-bit WAVs:
  audio/bgm.wav        drone bed (Pa-Sa-Sa-low Sa plucks with a jivari bloom, a low pad, reverb)
  audio/sfx-track.wav  soft foley at the composition's moments, read from audio/sfx-cues.json
Adapted from projects/night-of-eight-lamps/audio/make_audio.py. No whooshes on scene changes
(AGENTS.md section 3); no bell or conch on the sacred figure (none is in this telling's scene).
Usage: python audio/make_audio.py [project_dir]
"""
import json
import sys
import wave
from pathlib import Path

import numpy as np

SR = 48000
proj = Path(sys.argv[1] if len(sys.argv) > 1 else "projects/pillar-of-fire")
DUR = float(json.loads((proj / "project.json").read_text(encoding="utf-8"))["duration_sec"])
N = int(SR * DUR)
(proj / "audio").mkdir(parents=True, exist_ok=True)


def t_axis(sec):
    return np.arange(int(SR * sec)) / SR


def fft_filter(x, lo=None, hi=None):
    """Band-limit with a smooth spectral mask (no scipy)."""
    n = len(x)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    m = np.ones_like(f)
    if lo:
        m *= 1 / (1 + (lo / np.maximum(f, 1e-3)) ** 4)
    if hi:
        m *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, n)


def env(n, a=0.005, d=1.0):
    t = np.arange(n) / SR
    return np.clip(t / max(a, 1e-4), 0, 1) * np.exp(-t / d)


def add(buf, sig, at, gain=1.0, pan=0.0):
    i = max(0, int(at * SR))
    if i >= len(buf):
        return
    s = sig[: len(buf) - i] * gain
    gl, gr = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    buf[i:i + len(s), 0] += s * gl * 1.414
    buf[i:i + len(s), 1] += s * gr * 1.414


def reverb(stereo, seconds=2.4, mix=0.28, seed=5):
    """Overlap-add FFT convolution with decaying-noise impulse responses (one per channel)."""
    rng = np.random.default_rng(seed)
    n_ir = int(SR * seconds)
    t = np.arange(n_ir) / SR
    out = np.zeros((len(stereo) + n_ir, 2))
    block = 1 << 17
    nfft = 1 << int(np.ceil(np.log2(block + n_ir)))
    for ch in range(2):
        ir = rng.standard_normal(n_ir) * np.exp(-t * 6.9 / seconds)
        ir = fft_filter(ir, lo=180, hi=5200)
        ir /= np.sqrt(np.sum(ir ** 2))
        H = np.fft.rfft(ir, nfft)
        x = stereo[:, ch]
        for s0 in range(0, len(x), block):
            seg = x[s0:s0 + block]
            y = np.fft.irfft(np.fft.rfft(seg, nfft) * H, nfft)[: len(seg) + n_ir]
            out[s0:s0 + len(y), ch] += y
    wet = out[: len(stereo)]
    return stereo * (1 - mix) + wet * mix * 1.6


def write(path, stereo, peak_db=-1.5):
    pk = np.max(np.abs(stereo)) or 1.0
    stereo = stereo / pk * (10 ** (peak_db / 20))
    pcm = (np.clip(stereo, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


# ---------------------------------------------------------------------- the drone bed
SA = 130.81  # C3: a shade lower than the sibling film, warmer under a female voice


def tanpura_pluck(f0, sec=4.2, seed=1):
    t = t_axis(sec)
    rng = np.random.default_rng(seed)
    y = np.zeros_like(t)
    centre = 3 + 15 * (1 - np.exp(-t / 0.9)) * np.exp(-t / 3.2)
    for k in range(1, 34):
        fk = f0 * k * (1 + 0.0004 * k)
        w = np.exp(-((k - centre) / 4.5) ** 2) * 0.7 + 0.3 / k
        decay = np.exp(-t / (2.6 / (1 + k * 0.035)))
        y += w * decay * np.sin(2 * np.pi * fk * t + rng.uniform(0, 2 * np.pi)) / (k ** 0.35)
    y *= np.clip(t / 0.004, 0, 1)
    return y / np.max(np.abs(y))


def make_bed():
    bed = np.zeros((N, 2))
    strings = [(SA * 0.75, -0.35), (SA, 0.15), (SA, 0.3), (SA * 0.5, -0.1)]
    plucks = [tanpura_pluck(f, seed=i + 1) for i, (f, _) in enumerate(strings)]
    rng = np.random.default_rng(11)
    cycle, offs = 3.4, [0.0, 0.62, 1.24, 1.86]
    c = 0.0
    while c < DUR:
        for (f, pan), p, o in zip(strings, plucks, offs):
            add(bed, p, c + o + rng.uniform(-0.015, 0.015), gain=0.32 * rng.uniform(0.9, 1.05), pan=pan)
        c += cycle
    t = np.arange(N) / SR
    pad = np.sin(2 * np.pi * SA * 0.5 * t) * 0.5 + np.sin(2 * np.pi * SA * 0.75 * t) * 0.22 + np.sin(2 * np.pi * SA * t) * 0.18
    pad *= 0.12 * (0.75 + 0.25 * np.sin(2 * np.pi * t / 11.0))
    bed[:, 0] += pad
    bed[:, 1] += pad * 0.96
    bed *= np.clip(t / 2.5, 0, 1)[:, None]
    bed = reverb(bed, seconds=3.2, mix=0.32, seed=7)
    write(proj / "audio" / "bgm.wav", bed, peak_db=-9.0)


# ---------------------------------------------------------------------- foley palette
R = np.random.default_rng(23)


def noise(sec):
    return R.standard_normal(int(SR * sec))


def paper_tap():
    x = fft_filter(noise(0.12), lo=600, hi=5000) * env(int(SR * 0.12), 0.002, 0.025)
    th = np.sin(2 * np.pi * 120 * t_axis(0.12)) * env(int(SR * 0.12), 0.002, 0.03)
    return x * 0.6 + th * 0.5


def paper_slide(sec=0.5):
    n = int(SR * sec)
    tt = np.arange(n) / SR
    return fft_filter(noise(sec), lo=1500, hi=6500) * np.sin(np.pi * np.clip(tt / sec, 0, 1)) ** 2 * 0.35


def fire_roar(sec=2.2):
    """The pillar catching: a low rumble swelling with crackle (no whoosh: a slow body, no pitch sweep)."""
    n = int(SR * sec)
    tt = np.arange(n) / SR
    shape = np.clip(tt / 0.6, 0, 1) * np.exp(-np.clip(tt - 0.6, 0, None) / 1.1)
    body = fft_filter(noise(sec), lo=60, hi=420) * shape * 2.2
    crackle = np.zeros(n)
    for _ in range(int(sec * 40)):
        i = int(R.uniform(0, n - 600))
        crackle[i:i + 600] += fft_filter(noise(600 / SR), lo=2000, hi=7000) * env(600, 0.0005, 0.004) * R.uniform(0.3, 1.0)
    return body + crackle * shape * 0.8


def wick(sec=0.6):
    n = int(SR * sec)
    out = np.zeros(n)
    for _ in range(9):
        i = int(R.uniform(0, n - 400))
        out[i:i + 400] += fft_filter(noise(400 / SR), lo=2500, hi=8000) * env(400, 0.0003, 0.003) * R.uniform(0.3, 1.0)
    return out * 0.7


def wing(sec=0.35):
    n = int(SR * sec)
    tt = np.arange(n) / SR
    return fft_filter(noise(sec), lo=250, hi=1600) * np.sin(np.pi * np.clip(tt / sec, 0, 1)) ** 3 * 0.6


def dig(sec=0.3):
    n = int(SR * sec)
    grit = fft_filter(noise(sec), lo=300, hi=2600) * env(n, 0.004, 0.07)
    thud = np.sin(2 * np.pi * 75 * t_axis(sec)) * env(n, 0.002, 0.06)
    return grit * 0.6 + thud * 0.7


def chime(f=880.0, sec=2.0):
    tt = t_axis(sec)
    y = np.zeros_like(tt)
    for ratio, amp, dec in [(1, 1.0, 0.9), (2.0, 0.35, 0.5), (3.01, 0.15, 0.3)]:
        y += amp * np.exp(-tt / dec) * np.sin(2 * np.pi * f * ratio * tt)
    return y * np.clip(tt / 0.004, 0, 1) * 0.35


def low_swell(sec=2.4):
    n = int(SR * sec)
    tt = np.arange(n) / SR
    shape = np.sin(np.pi * np.clip(tt / sec, 0, 1)) ** 1.6
    return (np.sin(2 * np.pi * SA * 0.5 * tt) * 0.6 + np.sin(2 * np.pi * SA * 0.75 * tt) * 0.3) * shape * 0.5


def door_creak(sec=1.0, f=70):
    tt = t_axis(sec)
    ph = 2 * np.pi * np.cumsum(f * (1 + 0.4 * np.sin(2 * np.pi * 3 * tt))) / SR
    saw = (ph / (2 * np.pi)) % 1.0 * 2 - 1
    return fft_filter(saw, lo=150, hi=1800) * np.sin(np.pi * np.clip(tt / sec, 0, 1)) * 0.35


KIND = {
    "tap": paper_tap, "slide": paper_slide, "fire": fire_roar, "wick": wick, "wing": wing,
    "dig": dig, "chime": chime, "swell": low_swell, "creak": door_creak,
}


def make_sfx():
    cues_path = proj / "audio" / "sfx-cues.json"
    if not cues_path.exists():
        print("no audio/sfx-cues.json; skipped the foley track")
        return
    cues = json.loads(cues_path.read_text(encoding="utf-8"))["cues"]
    buf = np.zeros((N, 2))
    for c in cues:
        fn = KIND[c["kind"]]
        add(buf, fn(), float(c["at"]), gain=float(c.get("gain", 0.5)), pan=float(c.get("pan", 0.0)))
    buf = reverb(buf, seconds=1.6, mix=0.22, seed=13)
    write(proj / "audio" / "sfx-track.wav", buf, peak_db=-6.0)
    print(f"sfx-track.wav: {len(cues)} cues")


if __name__ == "__main__":
    make_bed()
    make_sfx()
    print(f"bgm.wav: {DUR:.2f} s")
