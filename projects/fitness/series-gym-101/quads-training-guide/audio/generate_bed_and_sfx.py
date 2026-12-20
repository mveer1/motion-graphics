#!/usr/bin/env python3
"""BGM and micro-SFX for quads-training-guide via .claude/skills/fitness/scripts/sinew_sound.py.

Calibrated with LOW BGM volume per user request and MGL-011:
bed_under_voice_db=23.5 pre-mux (~27.5 dB below speech post-mux after studio mux attenuation),
plus subtle tactile rep/cue SFX and a resonant spark landing (MGL-006).
Run: .venv/bin/python projects/fitness/series-gym-101/quads-training-guide/audio/generate_bed_and_sfx.py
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

cues_text = (HERE.parent / 'src' / 'cues.js').read_text()
obj_str = re.search(r'window\.CUES\s*=\s*(\{.*?\});', cues_text, re.S).group(1)
obj_json = re.sub(r'(\b[a-zA-Z0-9_]+\b)\s*:', r'"\1":', obj_str)
C = json.loads(obj_json)
DUR = json.loads((HERE.parent / 'project.json').read_text())['duration_sec']


def tops(at, per, n, frac=0.45):
    return [at + frac * per + k * per for k in range(n)]


E = [(0.1, 'pop')]
E += [(t, 'rep') for t in tops(0.0, 3.4, 3)]
E += [(C['s1_mid'] + 0.6 + k * 0.18, 'tick') for k in range(4)]

# s2 anatomy
E += [(C['s2'], 'pop'), (C['s2_vasti'], 'tick'), (C['s2_rf'], 'tick'), (C['s2_fold'], 'pop')]

# s3 Barbell Back Squat
E += [(C['s3'], 'pop'), (C['s3_deep'], 'tick'), (C['s3_cue'], 'tick'), (C['s3_range'], 'stamp')]
E += [(t, 'rep') for t in tops(C['s3'] + 0.2, 3.4, 6, 0.46)]

# s4 45-Degree Leg Press
E += [(C['s4'], 'pop'), (C['s4_brace'], 'tick'), (C['s4_hips'], 'stamp'), (C['s4_top'], 'pop')]
E += [(t, 'rep') for t in tops(C['s4'] + 0.2, 3.6, 6, 0.48)]

# s5 Dumbbell Split Squat
E += [(C['s5'], 'pop'), (C['s5_emg'], 'tick'), (C['s5_tracks'], 'stamp'), (C['s5_drop'], 'tick')]
E += [(t, 'rep') for t in tops(C['s5'] + 0.2, 3.2, 6, 0.50)]

# s6 Machine Leg Extension
E += [(C['s6'], 'pop'), (C['s6_hip'], 'tick'), (C['s6_rct'], 'stamp'), (C['s6_pivot'], 'tick')]
E += [(t, 'rep') for t in tops(C['s6'] + 0.2, 3.4, 7, 0.35)]

# s7 Blueprint & resonant close (MGL-006)
E += [(C['s7'] + 0.3 + k * 0.18, 'tick') for k in range(4)]
E += [(C['s7_meta'] + 0.3, 'pop'), (C['s7_meta'] + 2.2, 'pop'), (C['s7_meta'] + 4.2, 'pop')]
E += [(C['s7_close'] + 0.8, 'spark')]

E = sorted((max(0.05, t), k) for t, k in E if t < DUR - 0.1)

if __name__ == '__main__':
    print(ss.build(
        HERE.parent,
        duration=DUR,
        events=E,
        mood='playful',
        bgm_track='menu-playful',
        bed_under_voice_db=23.5,
        gains={'rep': 0.38, 'tick': 0.36, 'pop': 0.40, 'stamp': 0.46, 'spark': 0.62}
    ))
