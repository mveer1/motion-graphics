#!/usr/bin/env python3
"""Bed and SFX for knees-past-toes, from the Sinew sound identity (.claude/skills/fitness/scripts/sinew_sound.py).

Event times come from src/cues.js (measured word times), the same cues the composition uses, so sound and picture
cannot drift apart. Rep thuds mark the bottom of the squat (AT + 0.46 * PER per rep, as in src/index.html), only in the
hook and the payoff so the evidence beats stay quiet. Run: .venv/bin/python projects/knees-past-toes/audio/generate_bed_and_sfx.py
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
AT, PER = 0.25, 3.4
END = C['speech_end']

bottoms = [AT + 0.46 * PER + k * PER for k in range(16)]
E = [(0.1, 'pop'), (C['toes'], 'tick'), (C['rule'], 'tick'), (C['moves'] - 0.05, 'stamp')]                          # s1 hook
E += [(t, 'rep') for t in bottoms if t < C['s2']]
E += [(C['study'] - 0.4, 'swell'), (C['seven'], 'pop'), (C['parallel'], 'tick'), (C['board'], 'pop'), (C['without'], 'pop')]  # s2 study
E += [(C['s3'] - 0.15, 'pulse'), (C['travel'] - 0.2, 'stamp'), (C['bar'], 'tick'), (C['hips'], 'pop'), (C['chest'], 'pop')]  # s3 mechanism
E += [(C['torque'], 'swell'), (C['joint'], 'tick'), (C['knee'] - 0.1, 'pop'), (C['fifth'] - 0.2, 'pop'), (C['h28'] - 0.1, 'pop'),
      (C['h300'] - 0.1, 'pop'), (C['ten'] - 0.05, 'stamp')]                                                           # s4 numbers
E += [(C['s5'] - 0.15, 'pulse'), (C['normal'] - 0.3, 'pop'), (C['shares'], 'pop'), (C['piling'] - 0.1, 'tick')]       # s5 payoff
E += [(t, 'rep') for t in bottoms if C['s5'] < t < END]
E += [(END, 'swell'), (END + 1.2, 'spark')]                                                                          # end card, logo
SECTIONS = [(0.0, 'home'), (C['s2'] - 0.15, 'lift'), (C['s4'] - 0.15, 'turn'), (C['s5'] - 0.15, 'home')]

if __name__ == '__main__':
    print(ss.build(HERE.parent, duration=DUR, events=E, sections=SECTIONS, gains={'rep': 0.5, 'tick': 0.45}))
