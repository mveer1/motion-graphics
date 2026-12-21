#!/usr/bin/env python3
"""Generate upbeat-loop BGM bed (MGL-011: 24-28 LU below speech post-mux) and tactile micro-SFX for romanian-deadlift."""
from pathlib import Path
import importlib.util
import json

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
ROOT = HERE.parents[4]

spec = importlib.util.spec_from_file_location('sinew_sound', ROOT / '.claude' / 'skills' / 'fitness' / 'scripts' / 'sinew_sound.py')
ss = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ss)

proj = json.loads((PROJECT / 'project.json').read_text(encoding='utf-8'))
DUR = float(proj['duration_sec'])

# Micro-SFX snapped to exact whisper-aligned words (zero whooshes on transitions).
events = [
    (0.19, 'tick'),   # Opening hook plumb-line draw
    (5.93, 'pop'),    # "thighs" highlight
    (6.76, 'pop'),    # "glutes" highlight
    (12.65, 'tick'),  # "still" soft-knee lock
    (14.84, 'tick'),  # "bar" vertical hug line
    (19.58, 'rep'),   # "flat" drive initiation
    (22.39, 'tick'),  # "tall" lockout
    (25.55, 'stamp'), # "rounding" mistake cue
    (27.45, 'pop'),   # "flat" fix snap
    (36.35, 'spark'), # Closing Sinew spark chime
]

res = ss.build(
    PROJECT,
    duration=DUR,
    events=events,
    bed_under_voice_db=22.0,  # + studio.py volume=0.6 (-4.44 dB) -> ~26.4 LU below speech (MGL-011: 24-28 LU)
    sfx_peak=0.16,
    seed=21,
    mood='playful',
    bgm_track='upbeat-loop',
    fade_out=1.6,
)
print(json.dumps(res, indent=2))

