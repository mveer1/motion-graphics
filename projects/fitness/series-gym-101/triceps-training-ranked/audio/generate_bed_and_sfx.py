#!/usr/bin/env python3
"""BGM and micro-SFX for triceps-training-ranked via sinew_sound.py."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
spec = importlib.util.spec_from_file_location('sinew_sound', ROOT / '.claude/skills/fitness/scripts/sinew_sound.py')
ss = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ss)

tl = json.loads((HERE / 'timeline.json').read_text())
T = {s['id']: s['start_time_sec'] for s in tl['scenes']}
DUR = 168.0

def pips(at, n):
    return [(at + 0.4 + k * 0.1, 'tick') for k in range(n)]

E = [(0.08, 'pop'), (T['s1'] + 2.4, 'tick')]
# s2 anatomy
E += [(T['s2'], 'pop'), (T['s2'] + 3.8, 'tick'), (T['s2'] + 8.5, 'tick'), (T['s2'] + 14.0, 'stamp')]
# s3 #1 overhead (5/5)
E += [(T['s3'], 'pop'), (T['s3'] + 5.0, 'stamp')] + pips(T['s3'] + 13.0, 5)
# s4 #2 lying ext (4/5)
E += [(T['s4'], 'pop'), (T['s4'] + 6.0, 'tick')] + pips(T['s4'] + 12.5, 4)
# s5 #3 dips (4/5)
E += [(T['s5'], 'pop'), (T['s5'] + 6.0, 'tick')] + pips(T['s5'] + 11.5, 4)
# s6 #4 pushdown (3/5)
E += [(T['s6'], 'pop'), (T['s6'] + 6.0, 'tick')] + pips(T['s6'] + 12.0, 3)
# s7 #5 close-grip (3/5)
E += [(T['s7'], 'pop'), (T['s7'] + 6.0, 'tick')] + pips(T['s7'] + 11.0, 3)
# s8 #6 kickback (1/5)
E += [(T['s8'], 'stamp'), (T['s8'] + 5.0, 'tick'), (T['s8'] + 11.0, 'tick')]
# s9 3 quick upgrades
E += [(T['s9'], 'pop'), (T['s9'] + 5.5, 'tick'), (T['s9'] + 11.5, 'tick')]
# s10 ranked weekly plan + spark logo
E += [(T['s10'], 'pop')] + [(T['s10'] + 0.5 + k * 0.14, 'tick') for k in range(6)] + [(164.7, 'spark')]

E = sorted((max(0.05, t), k) for t, k in E if t < DUR - 0.1)

if __name__ == '__main__':
    print(ss.build(
        HERE.parent,
        duration=DUR,
        events=E,
        mood='playful',
        bgm_track='menu-playful',
        bed_under_voice_db=20.0,
        gains={'rep': 0.38, 'tick': 0.34, 'pop': 0.40, 'stamp': 0.44, 'spark': 0.58}
    ))

