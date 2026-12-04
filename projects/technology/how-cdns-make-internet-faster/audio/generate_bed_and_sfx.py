#!/usr/bin/env python3
"""Synthesise the how-cdns-make-internet-faster bed and foley. Original, deterministic, no samples, no licences. Cue times come from audio/words.json."""
import json
import re
import wave
from pathlib import Path

import numpy as np
from scipy.signal import lfilter

HERE = Path(__file__).parent
SR = 44100
rng = np.random.default_rng(7272)

TL = json.loads((HERE / "timeline.json").read_text())
SC = {s["id"]: (s["start_time_sec"], s["end_time_sec"]) for s in TL["scenes"]}
START = {k: v[0] for k, v in SC.items()}
END = TL["total_duration_sec"] + 2.6          # the held end frame, as in the composition
WORDS = json.loads((HERE / "words.json").read_text())["scenes"]
FLAT = [dict(w, scene=s) for s, ws in WORDS.items() for w in ws]


def norm(x):
    return re.sub(r"[^a-z0-9]", "", x.lower())


def say(scene, phrase, nth=1, edge="start", off=0.0):
    """Onset (or end) of the nth spoken `phrase` inside `scene`, in film time."""
    want = [norm(p) for p in phrase.split()]
    ws = WORDS[scene]
    seq = [norm(w["text"]) for w in ws]
    hits = [i for i in range(len(seq) - len(want) + 1) if seq[i:i + len(want)] == want]
    i = hits[nth - 1]
    return (ws[i]["start"] if edge == "start" else ws[i + len(want) - 1]["end"]) + off


# ---------------------------------------------------------------- tiny synth kit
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
    if i < 0 or i >= len(buf):
        return
    j = min(len(buf), i + len(snd))
    buf[i:j] += gain * snd[: j - i]


def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    return lfilter([1 - a], [1, -a], x)


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)

# ---------------------------------------------------------------- bed: a quiet network hum, a slow pulse, a faint ping field
tt = t(END)
n_tt = len(tt)
pad_env = np.interp(tt, [0, 1.0, START["s3"], START["s4"], START["s5"], START["s6"], END - 3, END], [0, 0.6, 0.6, 0.7, 0.8, 0.7, 0.45, 0.0])
pad = np.zeros(n_tt)
for f, g in ((98.0, 0.7), (146.83, 0.45), (196.0, 0.3), (293.66, 0.16)):
    pad += g * (np.sin(2 * np.pi * f * tt) + 0.15 * np.sin(2 * np.pi * 2 * f * tt)) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.06 * tt + f))
pad *= pad_env
bpm = 100.0
step = 60.0 / bpm / 2
tick_gain = np.interp(np.arange(0, END, step), [0, START["s2"], START["s4"], START["s5"], END - 3, END], [0.9, 0.5, 0.45, 0.6, 0.4, 0.0])
shaker = np.zeros(n_tt)
k = t(0.03)
for i, at in enumerate(np.arange(0, END - 0.1, step)):
    f = 2800 if i % 2 == 0 else 2000
    snd = (rng.standard_normal(len(k)) * 0.5 + np.sin(2 * np.pi * f * k)) * env(0.03, 0.0005, 0.006)
    place(shaker, snd, at, tick_gain[i] * (1.0 if i % 4 == 0 else 0.55))
pulse = np.zeros(n_tt)
beat = 60.0 / bpm
kk = t(0.34)
kick = np.sin(2 * np.pi * 50 * (1 - 0.3 * kk / 0.34) * kk) * env(0.34, 0.004, 0.09)
at = START["s2"]
while at < END - 3.5:
    g = np.interp(at, [START["s2"], START["s3"], START["s4"], START["s5"], START["s6"], END - 3.5], [0.4, 0.55, 0.5, 0.7, 0.55, 0.0])
    place(pulse, kick, at, g)
    at += beat
bed = pad + shaker * 0.5 + pulse * 0.8
with wave.open(str(HERE / "narration-full.wav"), "rb") as w:
    v = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
target = rms_db(v) - 11.6
bed = bed / (np.sqrt(np.mean(np.square(bed))) + 1e-9) * 10 ** (target / 20)
write(HERE / "bed.wav", bed)

# ---------------------------------------------------------------- foley
sfx = np.zeros(int(END * SR))
def tick(at, g=0.3, f=3200):
    k = t(0.03)
    place(sfx, (rng.standard_normal(len(k)) * 0.5 + np.sin(2 * np.pi * f * k)) * env(0.03, 0.0005, 0.006), at, g * 0.6)


def tap(at, g=0.5):
    k = t(0.08)
    place(sfx, np.sin(2 * np.pi * 1700 * k) * env(0.08, 0.001, 0.015), at, g * 0.4)


def thud(at, f=88, g=0.9, dur=0.28):
    k = t(dur)
    body = np.sin(2 * np.pi * f * (1 - 0.35 * k / dur) * k) * env(dur, 0.002, 0.07)
    nz = lp(rng.standard_normal(len(k)), 1800) * env(dur, 0.001, 0.02)
    place(sfx, body + 0.5 * nz, at, g * 0.8)


def scratch(at, dur=0.4, g=0.3):
    k = t(dur)
    x = rng.standard_normal(len(k))
    x = lp(x, 6000) - lp(x, 1500)
    place(sfx, x * np.minimum(k / 0.04, 1) * np.exp(-k / (dur * 0.5)), at, g)


def chime(at, f, g=0.7, dur=0.9):
    """A coin-bell: two partials with a bright transient. f is the fundamental."""
    k = t(dur)
    s = (np.sin(2 * np.pi * f * k) + 0.45 * np.sin(2 * np.pi * f * 2.76 * k) + 0.2 * np.sin(2 * np.pi * f * 5.4 * k)) * env(dur, 0.002, 0.28)
    s += 0.25 * lp(rng.standard_normal(len(k)), 7000) * env(dur, 0.0008, 0.015)
    place(sfx, s, at, g * 0.55)


C5, E5, G5, C6 = 523.25, 659.25, 783.99, 1046.5
CLIMB = [C5, E5, G5, C6]


def blip(at, f=1200, g=0.3, dur=0.12):
    k = t(dur)
    place(sfx, np.sin(2 * np.pi * f * k) * env(dur, 0.001, 0.03), at, g)

# s1: the clock ticks with the packet; arrival thud; the cheat is a bright ping
for i in range(12):
    tick(0.15 + i * 0.24, 0.16 + 0.01 * i, 1500 + 70 * i)
thud(3.0, 80, 0.5, 0.25)
chime(say("s1", "cheat"), G5, 0.45, 0.7)
# s2: endpoints, the km bracket, the packet out and back, three round trips
tap(say("s2", "mumbai"), 0.4); tap(say("s2", "new york"), 0.4)
t0 = say("s2", "twelve")
for i in range(16):
    tick(t0 - 0.1 + 1.5 * (i / 16), 0.14 + 0.004 * i, 1200 + 60 * i)
t_light = say("s2", "light")
for i in range(11):
    tick(t_light + 1.35 * (i / 11), 0.12, 1800)
thud(t_light + 1.35, 78, 0.45, 0.22)
for i in range(11):
    tick(t_light + 1.55 + 1.35 * (i / 11), 0.12, 1400)
tap(t_light + 2.9, 0.4)
tap(say("s2", "tenth"), 0.35)
t_pg = say("s2", "page")
for j in range(2):
    blip(t_pg - 0.05 + 0.52 * j, 900, 0.22); blip(t_pg + 0.19 + 0.52 * j, 700, 0.22)
thud(t_pg + 1.0, 70, 0.55, 0.3)
# s3: the strike, the CDN card, copies fan out, the local edge
tap(say("s3", "cheat") + 0.6, 0.45)
tap(say("s3", "cdn"), 0.5)
t_c = say("s3", "copies")
for i in range(18):
    blip(t_c + 1.9 * (i / 18) ** 0.95, 900 + 45 * i, 0.16, 0.1)
chime(say("s3", "edge") - 0.25, E5, 0.5, 0.8)
# s4: miss, long red trip, copy kept, three quick hits
tap(say("s4", "visitor"), 0.4)
blip(say("s4", "miss"), 330, 0.35, 0.3)
t_f = say("s4", "fetches")
for i in range(10):
    tick(t_f + 1.0 * (i / 10), 0.12, 1300)
for i in range(10):
    tick(say("s4", "origin") + 0.1 + 1.0 * (i / 10), 0.12, 1100)
chime(say("s4", "copy") + 0.15, C5, 0.55, 0.9)
t_h = say("s4", "hit") + 0.05
for i in range(3):
    blip(t_h + 0.28 * i, 1500, 0.28, 0.08); chime(t_h + 0.28 * i + 0.44, CLIMB[i + 1], 0.3, 0.4)
# s5: the bars
tap(say("s5", "round"), 0.4)
tap(say("s5", "five"), 0.4)
t_r = say("s5", "roughly")
for i in range(14):
    tick(t_r + 0.55 + 0.9 * (i / 14) ** 0.9, 0.16 + 0.004 * i, 1500 + 60 * i)
t_land = say("s5", "twenty-five") + 0.6
thud(t_land, 62, 0.8, 0.4); chime(t_land, C6, 0.5, 0.9)
# s6: struck claim, the file lands next door, a last ping
tap(say("s6", "speed") - 0.3, 0.4)
tap(say("s6", "light") + 0.05, 0.45)
tap(say("s6", "move"), 0.45)
t_d = say("s6", "file") + 0.6
chime(t_d, G5, 0.5, 0.8)
thud(t_d, 72, 0.5, 0.3)
for i in range(3):
    blip(t_d + 0.6 + 0.9 * i, 1500, 0.2, 0.08); blip(t_d + 0.9 + 0.9 * i, 1900, 0.2, 0.08)
chime(END - 1.9, C5, 0.7, 1.4)

peak = np.max(np.abs(sfx))
sfx = sfx / (peak or 1) * 0.2
write(HERE / "sfx-track.wav", sfx)
print("bed.wav + sfx-track.wav written, %.2f s" % END)
