#!/usr/bin/env python3
"""BGM and micro-SFX for calf-training-ranked via .claude/skills/fitness/scripts/sinew_sound.py.

Uses curated multi-mood Openverse BGM (assets/audio/bgm/playful/menu-playful.wav) instead of the
retired synthetic Dmaj7 bed, paired with word-snapped micro-SFX events from src/cues.js.
Run: .venv/bin/python projects/fitness/series-gym-101/calf-training-ranked/audio/generate_bed_and_sfx.py
"""
import importlib.util
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
spec = importlib.util.spec_from_file_location('sinew_sound', ROOT / '.claude/skills/fitness/scripts/sinew_sound.py')
ss = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ss)
C = json.loads(re.search(r'window\.CUES = (\{.*\});', (HERE.parent / 'src' / 'cues.js').read_text(), re.S).group(1))
DUR = json.loads((HERE.parent / 'project.json').read_text())['duration_sec']
END = C['speech_end']


def tops(at, per, n):
    return [at + 0.46 * per + k * per for k in range(n)]


E = [(0.1, 'pop')]
E += [(t, 'rep') for t in tops(0.2, 3.0, 2)]                                                    # s1 hook
E += [(C['which'] + 1.1 + k * 0.16, 'tick') for k in range(6)]                                   # six stations reveal
E += [(C['s1_end'] - 0.45, 'swell')]
E += [(C['gastro'] - 0.15, 'pop'), (C['above'] - 0.2, 'tick'), (C['soleus'] - 0.15, 'pop'),
      (C['below'] - 0.15, 'tick'), (C['bend'] - 0.1, 'pulse'), (C['slack'] - 0.4, 'pop')]       # s2 anatomy
E += [(C['s3'], 'pop'), (C['straight'] - 0.2, 'tick'), (C['trial3'], 'tick'), (C['twelve'], 'pop'),
      (C['five3'], 'stamp'), (C['rx3'], 'pop')]                                                   # s3 standing (5/5 Epic)
E += [(t, 'rep') for t in tops(C['s2_end'] + 0.15, 3.2, 6)]
E += [(C['s3_end'] - 0.05, 'swell'), (C['s4'], 'pop')]                                            # s4 single-leg (4/5 Strengthmaxxing)
E += [(t, 'rep') for t in tops(C['s4'] + 0.35, 3.2, 4)]
E += [(C['heel4'], 'tick'), (C['four4'], 'stamp'), (C['rx4'], 'pop')]
E += [(C['s4_end'] - 0.05, 'swell'), (C['s5'], 'pop')]                                            # s5 donkey (4/5 Strengthmaxxing)
E += [(t, 'rep') for t in tops(C['s5'] + 0.35, 3.1, 4)]
E += [(C['hinge'], 'tick'), (C['four5'], 'stamp'), (C['rx5'], 'pop')]
E += [(C['s5_end'] - 0.05, 'swell'), (C['s6'], 'pop')]                                            # s6 seated (3/5 Great)
E += [(t, 'rep') for t in tops(C['s6'] + 0.35, 3.4, 5)]
E += [(C['bend6'], 'tick'), (C['barely'], 'pop'), (C['three6'], 'stamp'), (C['rx6'], 'pop')]
E += [(C['s6_end'] - 0.05, 'swell'), (C['s7'], 'pop'), (C['spring'], 'tick'), (C['two7'], 'stamp'), (C['rx7'], 'pop')]   # s7 jumps
E += [(C['s7_end'] - 0.05, 'swell'), (C['s8'], 'pop'), (C['tiny'], 'tick'), (C['one8'], 'stamp'), (C['rx8'], 'pop'), (C['s8_end'] - 0.1, 'swell')]   # s8 walking
E += [(C['one9'] - 0.3, 'pop'), (C['bounce'], 'tick'), (C['bounce'] + 0.33, 'tick'),
      (C['two9'] - 0.3, 'pop'), (C['small'] - 0.3, 'tick'), (C['trial9'] + 0.15, 'pop'),
      (C['ten'] - 0.25, 'tick'), (C['half'] - 0.25, 'pop'),
      (C['three9'] - 0.35, 'swell'), (C['stand9'], 'pop'), (C['sit9'] - 0.35, 'swell'), (C['sit9'] + 0.25, 'pop')]   # s9 upgrades
E += [(C['standtall'] - 0.2, 'swell')] + [(C['standtall'] + 0.9 + i * 0.26, 'tick') for i in range(6)] + [(END + 0.2, 'swell'), (END + 1.15, 'spark')]   # s10 close
E = sorted((max(0.05, t), k) for t, k in E if t < DUR - 0.05)

if __name__ == '__main__':
    print(ss.build(HERE.parent, duration=DUR, events=E, mood='playful', bgm_track='menu-playful',
                   bed_under_voice_db=15.0, gains={'rep': 0.5, 'tick': 0.45}))
