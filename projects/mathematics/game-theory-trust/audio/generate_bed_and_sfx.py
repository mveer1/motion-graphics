#!/usr/bin/env python3
"""Synthesise this project's music bed and foley track. Original, deterministic (seeded), no samples, no licences.

  bed.wav        a dim minimalist bed: a warm A-minor pad that deepens through the dominance check (s3) and resolves
                 to a major third when the hook card returns (s6), plus a soft low pulse that starts with the grid build
                 (s2). No melody, so it never competes with the narration.
  sfx-track.wav  tactile micro-sounds for the visual events: stamp thuds, soft pops for numbers and pills, taps for
                 tokens, ticks for chips and chords, chimes for the 1st-place badge. No whooshes.
Cue times mirror src/index.html against audio/timeline.json (measured narration).
Run: .venv/bin/python projects/game-theory-trust/audio/generate_bed_and_sfx.py   (needs numpy + scipy)
"""
import wave
from pathlib import Path

import numpy as np
from scipy.signal import lfilter

HERE = Path(__file__).parent
SR = 44100
END = 45.0
rng = np.random.default_rng(1980)


def t(n):
    return np.arange(int(n * SR)) / SR


def write(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def env(n, a=0.005, d=0.2):
    k = t(n)
    return np.minimum(k / a, 1) * np.exp(-k / d)


def place(buf, snd, at, gain=1.0):
    i = int(at * SR)
    j = min(len(buf), i + len(snd))
    if 0 <= i < len(buf):
        buf[i:j] += gain * snd[: j - i]


def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    return lfilter([1 - a], [1, -a], x)


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)


# ---------------------------------------------------------------- music bed
tt = t(END)
n_tt = len(tt)
# A minor pad (A2, E3, A3, C4); C-sharp joins at the close so the last chord resolves to A major
pad = np.zeros(n_tt)
for f, g in ((110.0, 0.8), (164.81, 0.5), (220.0, 0.4), (261.63, 0.25)):
    pad += g * (np.sin(2 * np.pi * f * tt) + 0.18 * np.sin(2 * np.pi * 2 * f * tt)) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.11 * tt + f))
major = np.interp(tt, [39.5, 41.5, 45], [0, 0.35, 0.35]) * np.sin(2 * np.pi * 277.18 * tt)
minor_fade = np.interp(tt, [39.5, 41.5, 45], [1, 0.4, 0.4])
pad = pad * minor_fade + 0.7 * major
pad_env = np.interp(tt, [0, 3, 6, 12.95, 24, 30, 35.9, 41, 44.2, 45], [0.0, 0.35, 0.5, 0.7, 0.7, 0.55, 0.55, 0.55, 0.5, 0.3])
pad *= pad_env

# soft low pulse at 84 bpm from the build (s2); a touch fuller in the check (s3), thin at the end
pulse = np.zeros(n_tt)
beat = 60.0 / 84
k = t(0.35)
kick = np.sin(2 * np.pi * 55 * (1 - 0.28 * k / 0.35) * k) * env(0.35, 0.004, 0.09)
at = 6.0
while at < END - 3:
    g = np.interp(at, [6.0, 9, 12.95, 24, 30, 41, 45], [0.0, 0.5, 0.75, 0.75, 0.5, 0.35, 0.0])
    place(pulse, kick, at, g)
    at += beat

bed = pad * 1.0 + pulse * 0.8

voice_path = HERE / "narration-full.wav"
if voice_path.exists():
    with wave.open(str(voice_path), "rb") as w:
        v = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    target = rms_db(v) - 11.6
else:
    target = -30.0
bed = bed / (np.sqrt(np.mean(np.square(bed))) + 1e-9) * 10 ** (target / 20)
write(HERE / "bed.wav", bed)

# ---------------------------------------------------------------- foley
sfx = np.zeros(int(END * SR))


def tick(at, g=0.3, f=3200):
    k = t(0.03)
    place(sfx, (rng.standard_normal(len(k)) * 0.5 + np.sin(2 * np.pi * f * k)) * env(0.03, 0.0005, 0.006), at, g * 0.6)


def thud(at, f=88, g=0.9, dur=0.28):
    k = t(dur)
    body = np.sin(2 * np.pi * f * (1 - 0.35 * k / dur) * k) * env(dur, 0.002, 0.07)
    nz = lp(rng.standard_normal(len(k)), 1800) * env(dur, 0.001, 0.02)
    place(sfx, body + 0.5 * nz, at, g * 0.8)


def stamp(at, g=0.9):
    thud(at, 70, g, 0.32)
    tick(at, 0.4, 1400)


def pop(at, f=620, g=0.5):
    k = t(0.12)
    place(sfx, np.sin(2 * np.pi * f * (1 + 0.5 * k / 0.12) * k) * env(0.12, 0.002, 0.03), at, g * 0.5)


def tap(at, g=0.5, f=1700):
    k = t(0.08)
    place(sfx, np.sin(2 * np.pi * f * k) * env(0.08, 0.001, 0.015), at, g * 0.4)


def scratch(at, dur=0.4, g=0.35):
    k = t(dur)
    x = rng.standard_normal(len(k))
    x = lp(x, 6000) - lp(x, 1500)
    place(sfx, x * np.minimum(k / 0.04, 1) * np.exp(-k / (dur * 0.5)), at, g)


def chime(at, f=880, g=0.5, dur=0.9):
    k = t(dur)
    s = sum(a * np.sin(2 * np.pi * f * m * k) for m, a in ((1, 1.0), (2.01, 0.35), (3.0, 0.12)))
    place(sfx, s * env(dur, 0.004, 0.22), at, g * 0.45)


# scene 1: the hook (0 - 5.5)
tap(1.1, 0.4, 900)                        # the two prisoners land in the both-betray cell
stamp(1.2, 0.85)                          # 2 . 2 stamps on "smart"
pop(2.6, 700, 0.5); pop(2.7, 780, 0.4)    # 1 . 1 on "extra year"
scratch(3.0, 0.4, 0.2); pop(3.1, 520, 0.5)  # the one-year bracket
for i, a in enumerate((3.5, 3.56, 3.62, 3.68)):
    tick(a, 0.22, 2800 + 90 * i)          # the title types on
tap(4.85, 0.3, 900)
# scene 2: the deal, cell by cell (5.975 - 12.95)
tick(6.1, 0.3, 2600); tap(6.35, 0.4, 1200); tap(6.55, 0.4, 1000)
for a in (7.0, 7.05, 7.4, 7.45, 7.9, 8.1):
    tick(a, 0.26, 3000)
pop(8.8, 560, 0.35); pop(8.9, 700, 0.5); pop(9.0, 780, 0.35)
pop(10.55, 480, 0.55); pop(10.6, 560, 0.4); pop(11.0, 640, 0.55)
tap(11.2, 0.4, 1000); tick(11.3, 0.3, 2400)
pop(11.9, 600, 0.5); pop(12.0, 680, 0.4)
tick(12.3, 0.3, 2200)
# scene 3: the check (12.95 - 24.2)
thud(12.95, 62, 0.3, 0.35)
scratch(13.15, 0.5, 0.18); tick(13.2, 0.3, 2000)
for a, land in ((14.3, 14.85), (15.8, 16.35), (18.5, 19.05), (19.15, 19.7)):
    tap(a + 0.05, 0.4, 1500); tick(land, 0.34, 2500)
pop(16.7, 540, 0.5)
scratch(16.95, 0.45, 0.2)
pop(17.3, 440, 0.45); pop(17.4, 620, 0.5); pop(17.5, 700, 0.35); tick(17.6, 0.3, 2000)
pop(19.95, 540, 0.5)
chime(20.3, 660, 0.35, 0.7); scratch(20.4, 0.6, 0.3)
tap(20.5, 0.3, 1400); tap(21.8, 0.3, 1400)
chime(23.35, 784, 0.45, 1.0)              # the definition card
# scene 4: the partner thinks the same way (24.225 - 30)
tick(24.35, 0.3, 2000); thud(24.45, 62, 0.3, 0.35)
tick(25.3, 0.25, 2400); tick(25.4, 0.25, 2600)
scratch(25.9, 0.7, 0.28); tick(25.95, 0.3, 2400)
for i in range(4):
    pop(26.5 + 0.22 * i, 520 + 60 * i, 0.4)   # the partner's own check
tap(27.45, 0.5, 700)
stamp(27.5, 1.0)                          # the heavy 2 . 2
scratch(28.25, 0.4, 0.2); pop(28.35, 500, 0.5)
chime(29.3, 523.25, 0.3, 1.2)             # the planned silence
# scene 5: why it is a dilemma (30 - 35.9)
tick(30.3, 0.3, 2200); scratch(30.8, 0.4, 0.18)
for a in (30.95, 31.0, 31.05, 31.25, 31.3, 31.35):
    tick(a, 0.16, 3000)
tick(31.35, 0.3, 2000); tap(31.5, 0.4, 900)
scratch(32.2, 0.5, 0.25)
tick(33.4, 0.3, 2200); scratch(33.7, 0.4, 0.2); pop(33.85, 500, 0.5)
pop(33.9, 620, 0.4); pop(34.4, 700, 0.35)
# scene 6: the loop (35.875 - 45)
tick(36.1, 0.25, 2200); tick(36.85, 0.3, 2400); tick(38.0, 0.3, 2400)
scratch(38.85, 0.45, 0.2); pop(39.0, 540, 0.5)
tick(40.4, 0.25, 2200); tick(40.7, 0.3, 2400)
pop(41.6, 700, 0.4)
for a in (42.2, 43.1, 44.0):
    tap(a, 0.3, 1100)
chime(43.6, 554.37, 0.35, 1.4)            # the major third of the resolution

peak = np.max(np.abs(sfx)) + 1e-9
sfx = sfx / peak * 0.24                  # about 12 dB under the voice, as measured on earlier films
write(HERE / "sfx-track.wav", sfx)
print("wrote bed.wav and sfx-track.wav; bed target %.1f dBFS rms" % target)
