#!/usr/bin/env python3
"""BGM bed (MGL-011: 24-28 LU below speech post-mux) and tactile micro-SFX for leg-press.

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
    (0.18, 'tick'),                     # opening depth-track draw
    (w['all_way'] + 0.5, 'tick'),       # sled bottoms out on "all the way"
    (w['same'], 'pop'),                 # "About the same." statement
    (w['thighs'], 'pop'),               # front of thighs light up
    (w['glutes'], 'pop'),               # glutes pin
    (w['stop'] + 0.3, 'tick'),          # sled reaches the stop line ("Hips stay down.")
    (w['press'], 'rep'),                # press through the whole foot
    (w['curl'] + 0.5, 'stamp'),         # hips curl up (mistake)
    (w['stop_line'] + 0.4, 'pop'),      # back to the stop line (fix)
    (w['cue_hips'], 'tick'),            # closing cues
    (w['cue_knees'], 'tick'),
    (w['cue_top'], 'tick'),
    (DUR - 2.3, 'spark'),               # Sinew mark
]

res = ss.build(
    PROJECT,
    duration=DUR,
    events=events,
    bed_under_voice_db=22.0,  # + studio.py volume=0.6 (-4.44 dB) -> ~26.4 LU below speech (MGL-011: 24-28 LU)
    sfx_peak=0.16,
    seed=124,
    mood='playful',
    bgm_track='upbeat-loop',
    fade_out=1.6,
)
print(json.dumps(res, indent=2))
