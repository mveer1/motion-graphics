#!/usr/bin/env python3
"""Bed and SFX for how-muscles-grow, from the Sinew sound identity (.claude/skills/fitness/scripts/sinew_sound.py).

Event times mirror src/index.html (measured narration). Run: .venv/bin/python projects/how-muscles-grow/audio/generate_bed_and_sfx.py
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
spec = importlib.util.spec_from_file_location('sinew_sound', ROOT / '.claude/skills/fitness/scripts/sinew_sound.py')
ss = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ss)

E = []
E += [(0.15, 'pop'), (1.55, 'tick'), (2.65, 'stamp'), (3.85, 'pop'), (6.4, 'swell')]          # s1 hook
E += [(t, 'rep') for t in (0.0, 2.5, 5.1)]
E += [(9.2, 'tick'), (10.4, 'swell'), (12.3, 'tick'), (12.6, 'pop'), (15.2, 'tick'), (17.2, 'tick'), (18.6, 'pulse')]  # s2 dive
E += [(22.2, 'pulse'), (23.2, 'tick'), (24.8, 'tick'), (27.4, 'pop'), (29.8, 'pop'), (32.2, 'tick'), (32.9, 'tick'),
      (35.5, 'pulse'), (35.9, 'pop'), (36.6, 'pop'), (38.0, 'tick')]                               # s3 signal
E += [(42.2, 'tick'), (44.1, 'tick'), (47.3, 'pop'), (48.5, 'tick'), (51.4, 'pop'), (53.8, 'pop'), (54.3, 'rep'), (55.0, 'pop')]  # s4
E += [(58.3 + i * 0.54, 'tick') for i in range(10)]                                                 # s5 weeks
E += [(60.4, 'pop'), (62.1, 'pop'), (64.8, 'pop'), (69.9, 'pop'), (72.6, 'pop'), (73.1, 'pop'), (75.7, 'tick')]
E += [(80.35, 'stamp'), (82.2, 'pop'), (83.8, 'pop'), (85.4, 'pop'), (87.3, 'pop'), (88.4, 'pop'), (92.8, 'spark')]  # s6
E += [(t, 'rep') for t in (80.4, 83.3, 86.2, 92.4, 95.0)]
SECTIONS = [(0.0, 'home'), (21.0, 'lift'), (40.7, 'turn'), (57.2, 'lift'), (79.95, 'home')]

if __name__ == '__main__':
    print(ss.build(HERE.parent, duration=97.5, events=E, sections=SECTIONS, gains={'rep': 0.55, 'tick': 0.45}))
