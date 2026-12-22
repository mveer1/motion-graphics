#!/usr/bin/env python3
"""BGM bed (MGL-011: 24-28 LU below speech post-mux) and tactile micro-SFX for barbell-ez-bar-curl.

Event times are read from the word anchors in src/cues.js (w.*), so once the 16 GB Mac snaps cues.js to the measured
audio/words.json, the SFX follow automatically. Run only after that (the provisional cues.js is an estimate).
"""
from pathlib import Path
import importlib.util
import json
import re

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
ROOT = HERE.parents[4]

spec = importlib.util.spec_from_file_location('sinew_sound', ROOT / '.claude' / 'skills' / 'fitness' / 'scripts' / 'sinew_sound.py')
ss = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ss)

proj = json.loads((PROJECT / 'project.json').read_text(encoding='utf-8'))
DUR = float(proj['duration_sec'])
cues = (PROJECT / 'src' / 'cues.js').read_text(encoding='utf-8')
if 'PROVISIONAL' in cues:
    print('WARNING: src/cues.js is still PROVISIONAL (estimated); snap it to audio/words.json first.')
w = {k: float(v) for k, v in re.findall(r'\b(\w+):\s*([\d.]+)', cues.split('w: {', 1)[1])}

# Tactile accents on the visual events (zero whooshes on transitions).
events = [
    (0.18, 'tick'),                     # 'Straight' tag snaps in
    (w['ez'] + 0.1, 'tick'),            # 'E-Z' tag snaps in
    (w['tie'], 'pop'),                  # "Tie." statement
    (w['sensors'], 'tick'),             # sensor dots on both biceps
    (w['wrists'] + 0.1, 'tick'),        # wrist-turn arc at the E-Z grip
    (w['pick'], 'pop'),                 # "Your call."
    (w['front'], 'pop'),                # front of the upper arms light up
    (w['pinned'], 'tick'),              # elbow ring: "Elbows pinned."
    (w['swing'] + 0.5, 'stamp'),        # hips swing the bar up (mistake)
    (w['drop'] + 0.2, 'pop'),           # plates shrink (fix)
    (w['cue_elbows'], 'tick'),          # closing cues
    (w['cue_body'], 'tick'),
    (w['cue_lower'], 'tick'),
    (w['vote'], 'tick'),                # tags return: 'Straight' / 'E-Z'
    (DUR - 2.3, 'spark'),               # Sinew mark
]

res = ss.build(
    PROJECT,
    duration=DUR,
    events=events,
    bed_under_voice_db=22.0,  # + studio.py volume=0.6 (-4.44 dB) -> ~26.4 LU below speech (MGL-011: 24-28 LU)
    sfx_peak=0.16,
    seed=116,
    mood='playful',
    bgm_track='upbeat-loop',
    fade_out=1.6,
)
print(json.dumps(res, indent=2))
