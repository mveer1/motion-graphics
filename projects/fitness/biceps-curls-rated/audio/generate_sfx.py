#!/usr/bin/env python3
"""Generate tactile micro-SFX track (audio/sfx-track.wav) for biceps-curls-rated.

Preserves the existing verified CC0 audio/bgm.wav (guitar-synth-beat.wav).
Places subtle tactile cues (pop/tick/stamp/rep/spark — zero transition whooshes) synced
to the measured VoiceStudio narration timestamps in audio/timeline.json.
"""
import importlib.util
import json
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
spec = importlib.util.spec_from_file_location('sinew_sound', ROOT / '.claude/skills/fitness/scripts/sinew_sound.py')
ss = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ss)

SR = ss.SR
DUR = 150.0
tl = json.loads((HERE / 'timeline.json').read_text())
T = {s['id']: s['start_time_sec'] for s in tl['scenes']}

def meter_ticks(at, count, step=0.08):
    return [(at + 0.35 + i * step, 'tick') for i in range(count)]

E = [(0.08, 'pop')]
# s2 anatomy tags
E += [(T['s2'], 'pop'), (T['s2'] + 0.8, 'tick'), (T['s2'] + 3.0, 'tick'), (T['s2'] + 5.8, 'tick')]
# s3 rubric + station 01 (5/5)
E += [(T['s3'], 'pop')] + meter_ticks(T['s3'], 5)
# s4 station 02 barbell (4/4)
E += [(T['s4'], 'pop')] + meter_ticks(T['s4'], 4)
# s5 station 03 hammer (3/5)
E += [(T['s5'], 'pop')] + meter_ticks(T['s5'], 4)
# s6 station 04 incline (4/3)
E += [(T['s6'], 'pop')] + meter_ticks(T['s6'], 4)
# s7 station 05 preacher + 12-wk trial
E += [(T['s7'], 'stamp')] + meter_ticks(T['s7'], 4)
# s8 station 06 bayesian + 10-wk trial
E += [(T['s8'], 'stamp')] + meter_ticks(T['s8'], 3)
# s9 station 07 standing cable
E += [(T['s9'], 'pop')] + meter_ticks(T['s9'], 4)
# s10 station 08 spider
E += [(T['s10'], 'pop')] + meter_ticks(T['s10'], 3)
# s11 station 09 concentration
E += [(T['s11'], 'pop')] + meter_ticks(T['s11'], 3)
# s12 station 10 chin-up
E += [(T['s12'], 'stamp')] + meter_ticks(T['s12'], 3)
# s13 10-station grid
E += [(T['s13'], 'pop')] + [(T['s13'] + 0.35 + i * 0.14, 'tick') for i in range(10)]
# s14 takeaway
E += [(T['s14'], 'pop'), (T['s14'] + 1.0, 'tick'), (T['s14'] + 2.2, 'tick')]
# s15 closing + Sinew sonic logo
E += [(T['s15'], 'pop'), (147.9, 'spark')]

GAINS = {'tick': 0.24, 'pop': 0.30, 'stamp': 0.34, 'rep': 0.26, 'spark': 0.45}

rng = np.random.default_rng(725420)
buf = np.zeros(int(DUR * SR), dtype=np.float64)
for t, kind in sorted(E):
    if t < 0 or t >= DUR - 0.1:
        continue
    snd = ss.sfx(kind, rng) * GAINS.get(kind, 0.3)
    i0 = int(t * SR)
    i1 = min(len(buf), i0 + len(snd))
    buf[i0:i1] += snd[:i1 - i0]

peak = float(np.max(np.abs(buf)))
if peak > 0.25:
    buf *= 0.25 / peak
    peak = 0.25

out_path = HERE / 'sfx-track.wav'
pcm = np.clip(buf * 32767.0, -32767, 32767).astype(np.int16)
with wave.open(str(out_path), 'wb') as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(pcm.tobytes())

print(f'Wrote {out_path} ({DUR}s, {len(E)} cues, peak={peak:.3f})')

