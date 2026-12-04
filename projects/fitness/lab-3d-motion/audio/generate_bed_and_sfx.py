#!/usr/bin/env python3
"""Bed and SFX for lab-3d-motion, from the Sinew sound identity (.claude/skills/fitness/scripts/sinew_sound.py).

Every event is derived from the SAME phase map the picture uses (src/studio/kits/fitness/exercises3d.js, T3.phaseAt): a soft tick where a
shortening phase starts, a thud where the rep reaches its end range, so the rep rhythm can be heard as well as seen. Scene and word times come
from src/cues.js (measured). Run: .venv/bin/python projects/lab-3d-motion/audio/generate_bed_and_sfx.py
"""
import importlib.util
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
spec = importlib.util.spec_from_file_location('sinew_sound', ROOT / '.claude/skills/fitness/scripts/sinew_sound.py')
ss = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ss)
C = json.loads(re.search(r'window\.CUES = (\{.*\});', (HERE.parent / 'src' / 'cues.js').read_text(), re.S).group(1))
DUR = json.loads((HERE.parent / 'project.json').read_text())['duration_sec']
PER, REPS, LEAD = 2.9, 3, 0.4                       # the same constants as src/index.html
# phase fractions that matter for sound: where the shortening phase starts and where the end range starts (exercises3d.js phaseMap)
PHASES = {'clip1': (0.04, 0.36), 'clip2': (0.52, 0.46), 'clip3': (0.04, 0.46)}     # (concentric start, end-range start)

E = [(0.05, 'pop')]
for clip, (up, end) in PHASES.items():
    t0 = C[clip] + LEAD
    for r in range(REPS):
        E.append((t0 + r * PER + up * PER, 'tick'))
        E.append((t0 + r * PER + end * PER, 'rep'))
E += [(C['s2'] - 0.1, 'pulse'), (C['s3'] - 0.1, 'pulse'), (C['film_end'] - 1.0, 'spark')]
SECTIONS = [(0.0, 'home'), (C['s2'] - 0.15, 'lift'), (C['s3'] - 0.15, 'turn')]

if __name__ == '__main__':
    print(ss.build(HERE.parent, duration=DUR, events=E, sections=SECTIONS, gains={'rep': 0.5, 'tick': 0.4, 'pulse': 0.5}))
