#!/usr/bin/env python3
"""Synthesise this project's music bed and foley track. Original, deterministic (seeded), no samples, no licences.

  bed.wav        minimal modular-synth pulse: a soft A-minor drone, a slow filtered pulse on every beat, sparse
                 high plucks; thins out under the timer scenes and fades out at the end
  sfx-track.wav  key and typing ticks, packet-arrival ticks, counter ticks, note thuds, ring sweeps, pen strikes;
                 no whooshes on scene changes
Cue times come from audio/words.json (measured narration), the same phrases src/index.html snaps to.
Run: .venv/bin/python projects/technology/type-a-url/audio/generate_bed_and_sfx.py   (needs numpy)
"""
import json
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
SR = 44100
tl = json.loads((HERE / "timeline.json").read_text())
WORDS = json.loads((HERE / "words.json").read_text())["scenes"]
END = tl["total_duration_sec"] + 2.8
rng = np.random.default_rng(2929)


def norm(w):
    return "".join(c for c in w.lower() if c.isalnum())


def T(scene, phrase, off=0.0, nth=1):
    want = [norm(x) for x in phrase.split()]
    seq = [norm(w["text"]) for w in WORDS[scene]]
    hits = [i for i in range(len(seq) - len(want) + 1) if seq[i:i + len(want)] == want]
    return WORDS[scene][hits[nth - 1]]["start"] + off


def t(n):
    return np.arange(int(n * SR)) / SR


def write(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def place(buf, snd, at, gain=1.0):
    i = int(at * SR)
    if i < 0 or i >= len(buf):
        return
    j = min(len(buf), i + len(snd))
    buf[i:j] += snd[: j - i] * gain


def env(n, a=0.003, d=0.1):
    k = t(n)
    return np.minimum(k / a, 1) * np.exp(-k / d)


def tick(f=2400, d=0.025):
    k = t(0.12)
    return np.sin(2 * np.pi * f * k) * env(0.12, 0.001, d) + 0.3 * rng.standard_normal(len(k)) * env(0.12, 0.0005, 0.008)


def thud(f=120):
    k = t(0.35)
    return np.sin(2 * np.pi * (f + 60 * np.exp(-k / 0.05)) * k) * env(0.35, 0.002, 0.09)


def blip(f=880, d=0.12):
    k = t(0.4)
    return (np.sin(2 * np.pi * f * k) + 0.4 * np.sin(2 * np.pi * 2 * f * k)) * env(0.4, 0.004, d)


def sweep(dur=0.8, f0=300, f1=2400):
    k = t(dur)
    ph = 2 * np.pi * np.cumsum(np.linspace(f0, f1, len(k))) / SR
    return np.sin(ph) * np.sin(np.pi * k / dur) ** 2 * 0.6


def scratch(dur=0.25):
    k = t(dur)
    x = rng.standard_normal(len(k))
    x = np.convolve(x, np.ones(6) / 6, mode="same")
    return x * np.minimum(k / 0.01, 1) * np.exp(-k / 0.12)


# ------------------------------------------------------------------ foley
sfx = np.zeros(int(END * SR))
# s1: typing ticks (15 chars from 0.15 s at 12 cps), Enter key
for i in range(15):
    place(sfx, tick(2000 + 90 * (i % 3), 0.02), 0.15 + i / 12, 0.45)
place(sfx, thud(180), T("s1", "lives"), 0.9)
place(sfx, tick(3200, 0.04), T("s1", "lives"), 0.8)
for k, at in enumerate([T("s1", "it asks"), T("s1", "four servers"), T("s1", "four servers", 0.42), T("s1", "four servers", 0.84)]):
    place(sfx, blip(660 + 110 * k, 0.1), at, 0.35)
# s2: number typing, card open, hop ticks
n0 = T("s2", "numbers")
for i in range(13):
    place(sfx, tick(2600, 0.02), n0 + i / 15, 0.35)
place(sfx, blip(520, 0.2), T("s2", "IP addresses", 0.1), 0.4)
place(sfx, blip(440, 0.2), T("s2", "So the browser needs", -0.45), 0.3)
h0 = T("s2", "server knows")
for i in range(5):
    place(sfx, tick(1800 + 160 * i, 0.03), h0 + i * 0.3, 0.45)
# s3: node reveals
for ph in ["asks a helper", "walks a chain"]:
    place(sfx, thud(150), T("s3", ph, 0.25), 0.5)
for a in [("The root server", 1), ("A dot com server", 1), ("Example dot com's own", 1)]:
    place(sfx, blip(700, 0.08), T("s3", a[0]), 0.35)
# s4/s5: arrivals, counter, notes
arr = [("s4", "nineteen milliseconds", -0.08), ("s4", "root server", 0.35), ("s5", "dot com server", 0.3), ("s5", "own server", 0.1)]
for sc, ph, off in arr:
    place(sfx, tick(1500, 0.05), T(sc, ph, off), 0.8)
for sc, ph in [("s4", "nineteen milliseconds"), ("s4", "Twenty more"), ("s5", "Twenty-seven more"), ("s5", "twenty-one more")]:
    at = T(sc, ph)
    for i in range(9):
        place(sfx, tick(3000 + 40 * i, 0.012), at + i * 0.07, 0.3)
    place(sfx, thud(110), at + 0.1, 0.35)
for sc, ph, off in [("s4", "The root points", 0.55), ("s5", "Twenty-seven more", 0.7), ("s5", "and there's the number", 0.2)]:
    place(sfx, thud(140), T(sc, ph, off), 0.8)
place(sfx, blip(990, 0.3), T("s5", "eighty-seven milliseconds"), 0.5)
# s6: slider drag and ring
d0 = T("s6", "two thousand kilometres", -0.2)
place(sfx, sweep(1.6, 300, 1500), d0, 0.4)
place(sfx, blip(1320, 0.25), T("s6", "twenty milliseconds"), 0.45)
# s7: rings draw, TTL card, labels
place(sfx, sweep(1.0, 400, 1800), T("s7", "Every answer"), 0.3)
place(sfx, blip(520, 0.2), T("s7", "time to live"), 0.45)
for ph in ["two days", "five minutes"]:
    place(sfx, tick(2200, 0.04), T("s7", ph), 0.6)
# s8: run again
place(sfx, tick(1500, 0.05), T("s8", "the resolver answers", 0.6), 0.8)
place(sfx, thud(130), T("s8", "from memory", 0.2), 0.6)
place(sfx, tick(1500, 0.05), T("s8", "from memory", 1.4), 0.7)
place(sfx, blip(760, 0.15), T("s8", "Your own computer"), 0.4)
# s9: clock runs, strike, skips, second run
place(sfx, sweep(T("s9", "note expires") - T("s9", "Wait past five"), 1800, 500), T("s9", "Wait past five"), 0.3)
place(sfx, scratch(0.3), T("s9", "note expires"), 0.6)
for ph in ["skips the root", "and the dot com"]:
    place(sfx, thud(90), T("s9", ph), 0.5)
place(sfx, tick(1500, 0.05), T("s9", "and asks only", 0.65), 0.8)
place(sfx, tick(1500, 0.05), T("s9", "the last stop", 0.65), 0.8)
for i in range(7):
    place(sfx, tick(3000 + 40 * i, 0.012), T("s9", "About forty") + i * 0.07, 0.3)
place(sfx, blip(990, 0.3), T("s9", "About forty", 0.5), 0.45)
# s10: claim typing, strike, ledger, final
c0 = tl["scenes"][-1]["start_time_sec"] + 0.15
for i in range(32):
    place(sfx, tick(2300, 0.02), c0 + i / 30, 0.3)
place(sfx, scratch(0.25), c0 + 32 / 30 + 0.15, 0.7)
for i, ph in enumerate(["Nobody tells", "your browser", "where a website", "lives"]):
    place(sfx, thud(100 + 20 * i), T("s10", ph), 0.5)
place(sfx, thud(180), T("s10", "It asks"), 0.6)
place(sfx, blip(880, 0.5), T("s10", "and it remembers", 0.6), 0.55)
sfx = sfx / max(1e-9, np.abs(sfx).max()) * 0.16

# ------------------------------------------------------------------ bed
x = t(END)
bed = np.zeros_like(x)
for f, g in [(110.0, 0.5), (164.8, 0.3), (220.0, 0.35), (329.6, 0.12)]:
    bed += g * np.sin(2 * np.pi * f * x + 0.4 * np.sin(2 * np.pi * 0.07 * x))
beat = 60 / 92
ph = (x % beat) / beat
bed += 0.55 * np.sin(2 * np.pi * 55 * x) * np.exp(-ph * 9) * (0.6 + 0.4 * (np.floor(x / beat) % 4 == 0))
ph2 = ((x + beat / 2) % beat) / beat
bed += 0.12 * np.sin(2 * np.pi * 440 * x) * np.exp(-ph2 * 22)
for at in np.arange(6, END - 4, 5.5):                          # sparse high plucks on A minor pentatonic
    f = [440, 523.25, 659.25, 784][int(rng.integers(0, 4))]
    place(bed, np.sin(2 * np.pi * f * t(1.2)) * env(1.2, 0.004, 0.35), at, 0.16)
quiet = np.ones_like(x)
for a, b in [(T("s7", "That's the slow way", -0.3), T("s7", "five minutes", 1.0))]:  # thin out under the timer scene
    quiet[(x > a) & (x < b)] = 0.6
bed *= quiet * np.minimum(x / 2.5, 1) * np.clip((END - x) / 2.5, 0, 1)
# level the bed about 17 dB under the measured narration
nar = wave.open(str(HERE / "narration-full.wav"))
raw = np.frombuffer(nar.readframes(nar.getnframes()), dtype=np.int16).astype(float) / 32768
voice_rms = np.sqrt(np.mean(raw ** 2))
bed = bed / np.sqrt(np.mean(bed ** 2)) * voice_rms * 10 ** (-17 / 20)
write(HERE / "bed.wav", bed)
write(HERE / "sfx-track.wav", sfx)
print("bed.wav and sfx-track.wav written; narration rms %.4f, end %.1f s" % (voice_rms, END))
