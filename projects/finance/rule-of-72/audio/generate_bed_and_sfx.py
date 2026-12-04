#!/usr/bin/env python3
"""Synthesise the rule-of-72 music bed and foley track. Original, deterministic (seeded), no samples, no licences.

  bed.wav        a dim clock: a warm A-minor pad, a tick-tock shaker from frame 1 (the hook is a clock), a soft low
                 pulse from the worked example (s2), the pulse thinning for the "why 72" ledger (s4), swelling through the
                 24-year bars (s5, s6) and falling away for the closing line. Levelled ~16 dB under the measured voice.
  sfx-track.wav  taps on every entrance, a soft tick per year while a ring runs, a chime on every doubling (the
                 pitch climbs C5 E5 G5 C6 with each doubling of the same account), stamp thuds on the 72 and the
                 7.5x, a rising ratchet while 7.5x counts up. No whooshes (AGENTS.md section 3).
Cue times are resolved from audio/words.json the same way src/index.html resolves them (the onset of the spoken word),
so the sound follows the picture when the narration moves.
Run: .venv/bin/python projects/rule-of-72/audio/generate_bed_and_sfx.py   (needs numpy + scipy)
"""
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


# ---------------------------------------------------------------- bed
tt = t(END)
n_tt = len(tt)

# warm pad: A2 + E3 + A3 + C4, slow movement
pad_env = np.interp(tt, [0, 1.2, SC["s4"][0], SC["s5"][0], SC["s6"][0] + 3, START["s7"], END - 3.0, END],
                    [0, 0.55, 0.55, 0.7, 0.9, 0.6, 0.45, 0.0])
pad = np.zeros(n_tt)
for f, g in ((110.0, 0.7), (164.81, 0.45), (220.0, 0.3), (261.63, 0.18)):
    pad += g * (np.sin(2 * np.pi * f * tt) + 0.18 * np.sin(2 * np.pi * 2 * f * tt)) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.07 * tt + f))
pad *= pad_env

# tick-tock shaker: 8th notes at 96 bpm, alternating pitch; strongest in the hook, softest under the ledger
bpm = 96.0
step = 60.0 / bpm / 2
tick_gain = np.interp(np.arange(0, END, step), [0, SC["s2"][0], SC["s4"][0], SC["s5"][0], END - 3, END],
                      [1.0, 0.55, 0.35, 0.6, 0.45, 0.0])
shaker = np.zeros(n_tt)
k = t(0.03)
for i, at in enumerate(np.arange(0, END - 0.1, step)):
    f = 2600 if i % 2 == 0 else 1900
    snd = (rng.standard_normal(len(k)) * 0.5 + np.sin(2 * np.pi * f * k)) * env(0.03, 0.0005, 0.006)
    place(shaker, snd, at, tick_gain[i] * (1.0 if i % 4 == 0 else 0.6))

# soft low pulse from the worked example, thinning under the ledger
pulse = np.zeros(n_tt)
beat = 60.0 / bpm
kk = t(0.36)
kick = np.sin(2 * np.pi * 50 * (1 - 0.3 * kk / 0.36) * kk) * env(0.36, 0.004, 0.09)
at = START["s2"]
while at < END - 3.5:
    g = np.interp(at, [START["s2"], START["s2"] + 1.5, SC["s4"][0], SC["s4"][0] + 1.0, SC["s5"][0], SC["s6"][0] + 3, START["s7"], END - 3.5],
                  [0.0, 0.6, 0.6, 0.25, 0.7, 0.95, 0.5, 0.0])
    place(pulse, kick, at, g)
    at += beat

bed = pad * 1.0 + shaker * 0.55 + pulse * 0.85
voice_path = HERE / "narration-full.wav"
with wave.open(str(voice_path), "rb") as w:
    v = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
target = rms_db(v) - 11.6     # ~16 dB under the voice after the mux (x0.6)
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


def year_ticks(t0, dur, n, g=0.12):
    """One soft tick per `dur/n` seconds, the pitch rising a little as the account grows."""
    for i in range(n):
        tick(t0 + dur * i / n, g, 2300 + 600 * i / n)


def run(t0, dur, laps, years_ticks, hue=1.0):
    """A ring run: year ticks, one climbing chime per lap, a soft thud on the last."""
    year_ticks(t0, dur, years_ticks)
    for kth in range(1, laps + 1):
        at = t0 + dur * kth / laps
        chime(at, CLIMB[kth - 1], 0.65)
        thud(at, 96, 0.28, 0.18)
    tap(t0 + dur + 0.02, 0.4)


# ---- s1: the hook
tap(0.0, 0.5)
tap(0.42, 0.4)                                   # line 2 lands
tap(0.9, 0.35)                                   # the ring tag
tap(say("s1", "seventy-two"), 0.5)               # the 72 pulses
t_close1 = say("s1", "interest rate", edge="end", off=0.3)
chime(t_close1, C5, 0.8)
thud(t_close1, 70, 0.55, 0.32)
# ---- s2: six percent
tap(say("s2", "six") - 0.1, 0.45)
for ph, nth in (("seventy-two", 1), ("divided", 1), ("six", 2), ("is", 1), ("twelve", 1)):
    tick(say("s2", ph, nth), 0.4, 2000)           # each equation term
scratch(say("s2", "twelve") + 0.2, 0.4, 0.25)    # the ring around 12
tap(say("s2", "twelve") + 0.1, 0.3)
lap2, lap2_end = say("s2", "your"), say("s2", "years", edge="end", off=0.25)
year_ticks(lap2, lap2_end - lap2, 12, 0.14)
chime(lap2_end, C5, 0.85)
thud(lap2_end, 70, 0.55, 0.32)
# ---- s3: three rates
thud(START["s3"] + 0.5, 90, 0.35, 0.2)           # the ring settles in its column
tap(say("s3", "three") - 0.05, 0.4)
for ph, off in (("three", 0.35), ("three", 0.45), ("three", 0.55), ("twenty-four", -0.1), ("twenty-four", 0.0)):
    tick(say("s3", ph) + off, 0.35, 2000)
t24 = say("s3", "twenty-four") - 0.1
year_ticks(t24 + 0.2, 0.5, 6, 0.18)
tap(say("s3", "twelve") - 0.05, 0.4)
for off in (0.3, 0.4):
    tick(say("s3", "twelve") + off, 0.35, 2000)
for ph, off in (("just", -0.1), ("just", 0.1), ("six", 0.0)):
    tick(say("s3", ph) + off, 0.35, 2000)
year_ticks(say("s3", "six") - 0.1 + 0.2, 0.4, 6, 0.18)
for at, f in ((say("s3", "double"), 700), (say("s3", "double") + 0.25, 840)):
    tap(at, 0.5)
    chime(at + 0.03, f, 0.35, 0.5)
for at, f in ((say("s3", "halve"), 600), (say("s3", "halve") + 0.25, 480)):
    tap(at, 0.5)
    chime(at + 0.03, f, 0.35, 0.5)
# ---- s4: why 72
t72 = say("s4", "why") + 0.05
thud(t72 + 0.1, 62, 0.8, 0.32)
tick(t72 + 0.1, 0.4, 1400)
t_rows = say("s4", "its")
for i in range(7):
    tap(t_rows + 0.1 * i, 0.3)
tap(say("s4", "eight") + 0.1, 0.45)
chime(say("s4", "eight"), G5, 0.45, 0.6)         # the 8% row: the near-exact one
for ph, nth in (("two", 1), ("three", 1), ("four", 1), ("six", 1), ("eight", 2), ("nine", 1), ("twelve", 1)):
    tick(say("s4", ph, nth) - 0.05, 0.5, 2400)
t_all = say("s4", "twelve") + 0.7
chime(t_all, E5, 0.5, 0.7)
tap(say("s4", "twelve") + 0.8, 0.5)
thud(say("s4", "twelve") + 0.8, 80, 0.5, 0.24)
# ---- s5: $1,000 for 24 years
for i in range(3):
    tap(say("s5", "give") + i * 0.12, 0.3)
for i in range(3):
    scratch(say("s5", "thousand") + i * 0.14, 0.3, 0.2)
tap(say("s5", "twenty-four"), 0.45)
t3, d3 = say("s5", "three"), say("s5", "six") - say("s5", "three") - 0.15
run(t3, d3, 1, 12)
t6, d6 = say("s5", "six"), say("s5", "twelve") - say("s5", "six") - 0.15
run(t6, d6, 2, 18)
t12, d12 = say("s5", "twelve"), say("s5", "fifteen") + 0.3 - say("s5", "twelve")
run(t12, d12, 4, 24)
t_tally = say("s5", "fifteen") + 1.35
for f in (C5, G5, C6):
    chime(t_tally, f, 0.45, 1.1)
thud(t_tally, 70, 0.7, 0.4)
# ---- s6: four times the rate, over seven times the money
tap(say("s6", "four") + 0.15, 0.45)
tap(say("s6", "four", 2), 0.4)
for i in range(4):                                # four doublings
    chime(say("s6", "doublings") - 0.2 + 0.18 * i, CLIMB[i], 0.4, 0.5)
    tick(say("s6", "doublings") - 0.2 + 0.18 * i, 0.4, 2600)
tap(say("s6", "not") + 0.05, 0.4)
chime(say("s6", "not") + 0.05, C5, 0.4, 0.5)
t_count = say("s6", "over") + 0.2
for i in range(26):                               # a rising ratchet while 1.0x counts up to 7.5x
    tick(t_count + 1.3 * (i / 26) ** 0.9, 0.16 + 0.004 * i, 1500 + 55 * i)
t_land = say("s6", "over") + 0.2 + 1.3
thud(t_land, 62, 0.85, 0.4)
chime(t_land, C6, 0.55, 0.9)
# ---- s7: every rate is a clock
tap(say("s7", "every"), 0.4)
tap(say("s7", "clock") - 0.05, 0.4)
tap(say("s7", "seventy-two"), 0.5)
t_close7 = say("s7", "doubles", edge="end", off=0.1)
chime(t_close7, C5, 0.85)
thud(t_close7, 70, 0.55, 0.32)
tap(t_close7 + 0.5, 0.4)
tick(t_close7 + 0.85, 0.3, 2000)
tick(t_close7 + 1.15, 0.3, 2000)

peak = np.max(np.abs(sfx))
sfx = sfx / (peak or 1) * 0.2
write(HERE / "sfx-track.wav", sfx)
print("bed.wav + sfx-track.wav written, %.2f s; bed target %.1f dBFS rms" % (END, target))
