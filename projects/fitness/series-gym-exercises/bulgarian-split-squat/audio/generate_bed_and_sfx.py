#!/usr/bin/env python3
"""PROVISIONAL BGM bed (MGL-011: 24-28 LU below speech post-mux) and tactile micro-SFX template for bulgarian-split-squat.
Re-snap event timestamps to measured VoxCPM2 audio/words.json on the 16 GB render host before running.
"""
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

# TODO: snap every timestamp below to measured audio/words.json on 16 GB host (zero whooshes on transitions).
events = [
    (0.18, 'tick'),   # Opening hook motion graphic
    (9.54, 'pop'),    # Working muscle 1 highlight
    (11.9, 'pop'),    # Working muscle 2 / setup pin
    (17.93, 'tick'),   # Slow core-mechanics initiation
    (21.25, 'tick'),   # Mid-range alignment check
    (26.25, 'rep'),    # Drive / finish initiation
    (30.75, 'tick'),   # Clean finish / lockout
    (33.97, 'stamp'),  # Mistake contrast cue
    (37.27, 'pop'),    # Fix snap cue
    (45.0, 'spark'), # Closing Sinew spark chime
]

res = ss.build(
    PROJECT,
    duration=DUR,
    events=events,
    bed_under_voice_db=22.0,  # + studio.py volume=0.6 (-4.44 dB) -> ~26.4 LU below speech (MGL-011: 24-28 LU)
    sfx_peak=0.16,
    seed=125,
    mood='playful',
    bgm_track='upbeat-loop',
    fade_out=1.6,
)
print(json.dumps(res, indent=2))
