"""Synthesised audio for night-of-eight-lamps: a tanpura-style drone bed and a cue-matched SFX track.

Deterministic (seeded numpy), standard library + numpy only. Writes 48 kHz stereo 16-bit WAVs:
  audio/bgm.wav        continuous drone bed (Pa-Sa-Sa-low Sa cycle with a moving 'jivari' bloom, a low pad, reverb)
  audio/sfx-track.wav  soft foley at the composition's moments (cue times mirror src/index.html)
No whooshes on scene dissolves (AGENTS.md section 3).
"""
import json
import sys
import wave
from pathlib import Path

import numpy as np

SR = 48000
DUR = 190.0
N = int(SR * DUR)
proj = Path(sys.argv[1] if len(sys.argv) > 1 else "projects/night-of-eight-lamps")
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


def env(n, a=0.005, d=1.0, shape=1.0):
    t = np.arange(n) / SR
    att = np.clip(t / max(a, 1e-4), 0, 1)
    return att * np.exp(-t / d) ** shape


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
SA = 138.59  # C#3


def tanpura_pluck(f0, sec=4.2, seed=1):
    """One pluck: harmonics whose weights follow a formant that sweeps upward and back (the jivari bloom)."""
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


bed = np.zeros((N, 2))
strings = [(SA * 0.75, -0.35), (SA, 0.15), (SA, 0.3), (SA * 0.5, -0.1)]  # Pa, Sa, Sa, low Sa
plucks = [tanpura_pluck(f, seed=i + 1) for i, (f, _) in enumerate(strings)]
rng = np.random.default_rng(11)
cycle, offs = 3.4, [0.0, 0.62, 1.24, 1.86]
c = 0.0
while c < DUR:
    for (f, pan), p, o in zip(strings, plucks, offs):
        add(bed, p, c + o + rng.uniform(-0.015, 0.015), gain=0.32 * rng.uniform(0.9, 1.05), pan=pan)
    c += cycle
t = np.arange(N) / SR
pad = (np.sin(2 * np.pi * SA * 0.5 * t) * 0.5 + np.sin(2 * np.pi * SA * 0.75 * t) * 0.22 + np.sin(2 * np.pi * SA * t) * 0.18)
pad *= 0.12 * (0.75 + 0.25 * np.sin(2 * np.pi * t / 11.0))
bed[:, 0] += pad
bed[:, 1] += pad * 0.96
fade = np.clip(t / 4.0, 0, 1)
bed *= fade[:, None]
bed = reverb(bed, seconds=3.2, mix=0.32, seed=7)
write(proj / "audio" / "bgm.wav", bed, peak_db=-9.0)

# ---------------------------------------------------------------------- SFX palette
R = np.random.default_rng(23)


def noise(sec):
    return R.standard_normal(int(SR * sec))


def bell(f, sec=3.0, bright=1.0):
    tt = t_axis(sec)
    y = np.zeros_like(tt)
    for ratio, amp, dec in [(1, 1.0, 1.4), (2.0, 0.5, 0.9), (2.76, 0.35 * bright, 0.6), (5.4, 0.18 * bright, 0.3), (8.93, 0.08 * bright, 0.18)]:
        y += amp * np.exp(-tt / (dec * sec / 3)) * np.sin(2 * np.pi * f * ratio * tt)
    return y * np.clip(tt / 0.003, 0, 1) / 1.8


def temple_bell(f=92.0, sec=7.0):
    tt = t_axis(sec)
    y = np.zeros_like(tt)
    for ratio, amp, dec in [(0.5, 0.6, 3.5), (1.0, 1.0, 2.8), (1.19, 0.6, 2.2), (1.56, 0.45, 1.6), (2.0, 0.4, 1.4), (2.74, 0.25, 0.9), (3.6, 0.12, 0.5)]:
        beat = 1 + 0.08 * np.sin(2 * np.pi * 0.9 * ratio * tt)
        y += amp * beat * np.exp(-tt / dec) * np.sin(2 * np.pi * f * ratio * tt)
    return y * np.clip(tt / 0.006, 0, 1) / 2.6


def paper_tap():
    x = fft_filter(noise(0.12), lo=600, hi=5000) * env(int(SR * 0.12), 0.002, 0.025)
    th = np.sin(2 * np.pi * 120 * t_axis(0.12)) * env(int(SR * 0.12), 0.002, 0.03)
    return x * 0.6 + th * 0.5


def flame_catch():
    n = int(SR * 0.5)
    return fft_filter(noise(0.5), lo=900, hi=3500) * env(n, 0.04, 0.16) * 0.5


def wood_knock(f=210):
    tt = t_axis(0.25)
    return (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.52 * tt)) * env(len(tt), 0.001, 0.05)


def creak(sec=1.0, f=70):
    tt = t_axis(sec)
    ph = 2 * np.pi * np.cumsum(f * (1 + 0.4 * np.sin(2 * np.pi * 3 * tt))) / SR
    saw = (ph / (2 * np.pi)) % 1.0 * 2 - 1
    return fft_filter(saw, lo=150, hi=1800) * np.sin(np.pi * np.clip(tt / sec, 0, 1)) * 0.5


def thunder():
    crack = fft_filter(noise(0.3), lo=400, hi=7000) * env(int(SR * 0.3), 0.001, 0.05)
    rumble = fft_filter(noise(3.0), hi=180) * env(int(SR * 3.0), 0.05, 0.9) * 4
    out = np.zeros(int(SR * 3.0))
    out[: len(crack)] += crack
    out += rumble
    return out


def swell(sec, lo, hi, peak=0.5):
    n = int(SR * sec)
    tt = np.arange(n) / SR
    shape = np.sin(np.pi * np.clip(tt / sec, 0, 1)) ** 1.5
    return fft_filter(noise(sec), lo=lo, hi=hi) * shape * peak


def water(sec, peak=0.5):
    x = swell(sec, 300, 2600, peak)
    tt = t_axis(sec)
    return x * (0.8 + 0.2 * np.sin(2 * np.pi * 7 * tt))


def droplet(f=1400):
    tt = t_axis(0.25)
    ph = 2 * np.pi * np.cumsum(f * np.exp(-tt * 6)) / SR
    return np.sin(ph) * env(len(tt), 0.001, 0.06)


def scratch(sec=1.1):
    n = int(SR * sec)
    y = np.zeros(n)
    k = 0.0
    while k < sec - 0.05:
        tick = fft_filter(noise(0.04), lo=2500, hi=8000) * env(int(SR * 0.04), 0.001, 0.01)
        i = int(k * SR)
        y[i:i + len(tick)] += tick[: n - i] * R.uniform(0.4, 1.0)
        k += R.uniform(0.05, 0.11)
    return y * 0.5


def footstep():
    tt = t_axis(0.18)
    return np.sin(2 * np.pi * 70 * tt) * env(len(tt), 0.002, 0.04) + fft_filter(noise(0.18), lo=300, hi=2200) * env(len(tt), 0.001, 0.02) * 0.4


def coin():
    tt = t_axis(0.8)
    y = sum(a * np.sin(2 * np.pi * f * tt) * np.exp(-tt / d) for f, a, d in [(2900, 1, 0.25), (4170, 0.6, 0.18), (6230, 0.35, 0.1)])
    return y * np.clip(tt / 0.001, 0, 1) * 0.5


def wings():
    n = int(SR * 2.6)
    y = np.zeros(n)
    for k in range(10):
        f = fft_filter(noise(0.12), lo=200, hi=1600) * env(int(SR * 0.12), 0.02, 0.04)
        i = int(k * 0.25 * SR)
        y[i:i + len(f)] += f * (1 - k / 12)
    return y


def crackle(sec):
    n = int(SR * sec)
    y = np.zeros(n)
    for _ in range(int(sec * 14)):
        i = R.integers(0, n - 800)
        y[i:i + 800] += fft_filter(noise(800 / SR), lo=1500, hi=6000) * env(800, 0.0005, 0.004) * R.uniform(0.3, 1)
    return y


# ---------------------------------------------------------------------- cue sheet (film seconds)
PENTA = [1, 9 / 8, 5 / 4, 3 / 2, 5 / 3, 2, 9 / 4, 5 / 2]
BELL0 = 554.37  # C#5, two octaves over the drone's Sa
sfx = np.zeros((N, 2))
cues = []


def cue(at, sig, gain, pan=0.0, label=""):
    add(sfx, sig, at, gain, pan)
    cues.append({"at": round(at, 2), "label": label, "gain": gain})


T0 = [0, 14, 34, 54, 74, 94, 114, 134, 154, 174]
# prologue
for k, a in enumerate([0.6, 0.85, 1.1]):
    cue(a, paper_tap(), 0.35, -0.2 + k * 0.2, "paper placed")
cue(5.4, wood_knock(200), 0.35, -0.3, "kaavad door")
cue(5.48, wood_knock(230), 0.32, 0.3, "kaavad door")
cue(5.5, creak(1.4, 60), 0.18, 0.0, "doors swing")
for k in range(8):
    a = 7.6 + k * 0.42
    cue(a, flame_catch(), 0.22, -0.5 + k / 7, "lamp catches")
    cue(a + 0.05, bell(BELL0 * PENTA[k], 2.6), 0.2, -0.5 + k / 7, f"lamp {k + 1} bell")
# lamp k lights in each telling's strip
for k in range(1, 9):
    a = T0[k] + 1.0
    cue(a, flame_catch(), 0.18, -0.7, "strip lamp catches")
    cue(a + 0.05, bell(BELL0 * PENTA[k - 1], 2.8), 0.2, -0.6, f"telling {k} bell")
# s2 Rama
for a in [16.4, 16.55, 16.7, 16.85, 17.4]:
    cue(a, paper_tap(), 0.3, -0.4, "folio piece placed")
cue(21.4, creak(0.9, 55), 0.22, 0.0, "bow lifted")
cue(23.4, creak(1.1, 48), 0.3, 0.0, "bow bends")
cue(24.6, thunder(), 0.7, 0.0, "bow breaks like thunder")
cue(26.4, bell(BELL0 * 2, 2.0, 0.6), 0.14, 0.5, "garland")
# s3 Hanuman
for a in [35.4, 35.7, 36.2, 36.4]:
    cue(a, paper_tap(), 0.26, -0.5, "screen piece placed")
cue(41.0, swell(1.6, 60, 400, 0.6), 0.5, -0.3, "he grows")
cue(43.6, swell(4.4, 250, 2200, 0.5), 0.42, 0.0, "wind of the leap")
for a in [44.8, 44.9, 45.0, 45.1, 45.2]:
    cue(a, paper_tap(), 0.22, 0.5, "Lanka placed")
cue(48.4, bell(BELL0 * 1.5, 1.6, 0.4), 0.12, 0.5, "he becomes small")
# s4 Shiva
for a in [55.3, 55.55, 56.0, 56.3, 56.6]:
    cue(a, paper_tap(), 0.3, 0.0, "diorama placed")
cue(58.4, bell(BELL0 * 2, 3.0, 0.5), 0.14, 0.0, "halo blooms")
cue(62.2, water(2.6, 0.6), 0.55, 0.4, "Ganga falls")
cue(64.4, water(2.2, 0.4), 0.38, 0.0, "whirling in the locks")
cue(66.6, paper_tap(), 0.3, 0.0, "lake placed")
cue(67.0, water(2.6, 0.35), 0.4, 0.0, "seven streams")
for k in range(7):
    cue(67.2 + k * 0.3, droplet(1100 + k * 90), 0.1, -0.8 + k * 0.27, "stream")
# s5 Ganesha
cue(75.3, paper_tap(), 0.3, -0.4, "niche placed")
cue(77.8, bell(BELL0 * 2, 3.0, 0.5), 0.13, -0.4, "halo blooms")
cue(79.4, swell(1.8, 700, 5000, 0.3), 0.35, 0.3, "scroll unrolls")
for a in [81.0, 82.15, 83.3, 84.45, 86.6, 87.75, 88.9]:
    cue(a, scratch(1.1), 0.32, 0.35, "pen writes")
# s6 Athena
for a in [96.6, 96.8, 97.0]:
    cue(a, paper_tap(), 0.28, 0.0, "band placed")
cue(100.0, water(0.9, 0.6), 0.45, 0.5, "salt spring")
cue(103.4, swell(1.4, 1200, 6000, 0.25), 0.3, 0.2, "olive grows")
for a in [104.4, 104.75, 105.1, 105.45]:
    cue(a, paper_tap(), 0.22, 0.2, "crown placed")
cue(106.8, coin(), 0.3, 0.5, "coin set down")
# s7 Odin
for a in [115.3, 115.55, 115.8, 116.6, 116.8]:
    cue(a, paper_tap(), 0.26, 0.3, "screen piece placed")
for s in range(6):
    cue(117.4 + s * 0.5, footstep(), 0.4, -0.6 + s * 0.08, "footstep")
cue(124.55, droplet(1500), 0.3, -0.1, "the pledge falls in")
for k in range(3):
    cue(124.6 + k * 0.35, bell(BELL0 * 3, 1.4, 0.3), 0.07, -0.1, "ripple")
cue(124.8, temple_bell(138.59, 5.0), 0.16, 0.0, "the well glows")
cue(128.0, wings(), 0.3, -0.2, "ravens fly")
# s8 Mahavira
for a in [135.3, 135.55, 135.9, 136.1, 136.3]:
    cue(a, paper_tap(), 0.28, 0.0, "diorama placed")
cue(138.8, swell(5.4, 1500, 7000, 0.12), 0.3, 0.0, "leaves fall")
cue(144.4, temple_bell(92.0, 7.0), 0.5, 0.0, "kevala: temple bell")
for k in range(3):
    cue(146.6 + k * 0.4, bell(BELL0 * PENTA[k * 2], 2.0, 0.5), 0.12, -0.3 + k * 0.3, "assembly ring")
# s9 Buddha
for a in [155.3, 156.6, 156.75, 156.9]:
    cue(a, paper_tap(), 0.26, -0.3, "relief placed")
cue(159.2, bell(BELL0 * 2, 3.0, 0.5), 0.13, 0.0, "nimbus blooms")
cue(161.2, swell(4.2, 40, 300, 0.8), 0.6, 0.0, "Mara's storm")
cue(161.2, crackle(3.8), 0.25, 0.0, "embers")
cue(165.6, thunder() * np.linspace(1, 0.3, int(SR * 3.0)), 0.45, 0.0, "the earth trembles")
cue(166.0, temple_bell(110.0, 6.0), 0.42, 0.0, "the earth bears witness")
for a in [167.2, 167.45, 167.7, 168.0]:
    cue(a, paper_tap(), 0.24, 0.0, "lotus placed")
# s10 finale
for k in range(8):
    cue(174.6 + k * 0.12, paper_tap(), 0.2, -0.8 + k * 0.23, "niche placed")
for k in range(8):
    a = 175.8 + k * 0.4
    cue(a, flame_catch(), 0.16, -0.8 + k * 0.23, "lamp catches")
    cue(a + 0.05, bell(BELL0 * PENTA[k], 2.6), 0.18, -0.8 + k * 0.23, f"finale lamp {k + 1}")
cue(186.8, temple_bell(92.0, 6.0), 0.35, 0.0, "the lamp is set down")

sfx = reverb(sfx, seconds=1.8, mix=0.2, seed=13)
write(proj / "audio" / "sfx-track.wav", sfx, peak_db=-3.0)
(proj / "audio" / "sfx-cues.json").write_text(json.dumps({"generator": "synthesised (numpy)", "cues": cues}, indent=1) + "\n", encoding="utf-8")
print("cues", len(cues))
