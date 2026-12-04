#!/usr/bin/env python3
"""Bed and SFX for hip-thrust-vs-squat, from the Sinew sound identity (.claude/skills/fitness/scripts/sinew_sound.py).

Event times come from src/cues.js (measured word times), the cues the composition uses. Rep thuds mark the top of the
hip thrust (AT + 0.42 * PER per rep) only in the hook and the payoff. Run: .venv/bin/python projects/hip-thrust-vs-squat/audio/generate_bed_and_sfx.py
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
AT, PER = 0.2, 3.4
END = C['speech_end']

tops = [AT + 0.42 * PER + k * PER for k in range(13)]
E = [(0.1, 'pop'), (C['glutes'], 'tick'), (C['nine'] - 0.1, 'stamp')]                                               # s1 hook
E += [(t, 'rep') for t in tops if t < C['s2']]
E += [(C['trial'] - 0.4, 'swell'), (C['beginners'] - 0.2, 'pop'), (C['half1'], 'tick'), (C['half2'], 'tick'), (C['same'], 'tick')]  # s2
E += [(C['s3'], 'pulse'), (C['activity'] - 0.2, 'pop'), (C['thrust3'] - 0.1, 'pop')]                                 # s3 activity
E += [(C['but'] - 0.1, 'swell'), (C['glutes4'] - 0.1, 'pop'), (C['thigh'] - 0.15, 'pop'), (C['thigh'] + 0.25, 'pop')]  # s4 growth
E += [(C['s5'] - 0.2, 'pulse'), (C['grew5'] - 0.05, 'tick'), (C['glutes5'] - 0.4, 'pop')]                            # s5 payoff
E += [(t, 'rep') for t in tops if C['s5'] < t < END]
E += [(END, 'swell'), (END + 1.2, 'spark')]
SECTIONS = [(0.0, 'home'), (C['s2'] - 0.15, 'lift'), (C['but'] - 0.1, 'turn'), (C['s5'] - 0.2, 'home')]

if __name__ == '__main__':
    print(ss.build(HERE.parent, duration=DUR, events=E, sections=SECTIONS, gains={'rep': 0.5, 'tick': 0.45}))
