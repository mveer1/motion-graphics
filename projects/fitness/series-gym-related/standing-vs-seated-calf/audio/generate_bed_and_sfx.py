#!/usr/bin/env python3
"""Bed and SFX for standing-vs-seated-calf, from the Sinew sound identity (.claude/skills/fitness/scripts/sinew_sound.py).

Event times come from src/cues.js (measured word times), the cues the composition uses. Rep thuds mark the top of each
calf raise (AT + 0.46 * PER per rep) in the hook and the payoff only. Run: .venv/bin/python projects/standing-vs-seated-calf/audio/generate_bed_and_sfx.py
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
AT, PER = 0.15, 3.0
END = C['speech_end']

tops = [AT + 0.46 * PER + k * PER for k in range(16)]
E = [(0.1, 'pop'), (C['barely'] - 0.1, 'stamp'), (C['standing'] - 0.2, 'pop'), (C['knee'] - 0.4, 'tick')]          # s1 hook
E += [(t, 'rep') for t in tops if t < C['two']]
E += [(C['two'] - 0.1, 'pulse'), (C['gastro'] - 0.15, 'pop'), (C['above'] - 0.2, 'tick'), (C['soleus'] - 0.15, 'pop'), (C['below'] - 0.15, 'tick')]  # s2
E += [(C['s3'] - 0.15, 'pulse'), (C['gastro3'] - 0.2, 'tick'), (C['short'] - 0.3, 'pop'), (C['slack'] - 0.2, 'pop')]  # s3
E += [(C['study'] - 0.3, 'swell'), (C['fourteen'], 'pop'), (C['nine'] - 0.1, 'pop'), (C['less'] - 0.6, 'pop'), (C['soleus4'] + 0.1, 'pop')]  # s4
E += [(C['s5'] - 0.15, 'pulse'), (C['long'] - 0.2, 'pop')]                                                             # s5
E += [(t, 'rep') for t in tops if C['s5'] < t < END]
E += [(END, 'swell'), (END + 1.2, 'spark')]
SECTIONS = [(0.0, 'home'), (C['two'] - 0.1, 'lift'), (C['s4'] - 0.15, 'turn'), (C['s5'] - 0.15, 'home')]

if __name__ == '__main__':
    print(ss.build(HERE.parent, duration=DUR, events=E, sections=SECTIONS, gains={'rep': 0.5, 'tick': 0.45}))
