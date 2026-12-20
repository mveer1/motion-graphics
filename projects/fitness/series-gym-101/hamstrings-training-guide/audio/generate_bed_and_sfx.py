#!/usr/bin/env python3
"""BGM and micro-SFX for hamstrings-training-guide via .claude/skills/fitness/scripts/sinew_sound.py.

Uses curated zero-vocal Openverse BGM calibrated low under narration (bed_under_voice_db=22.0 pre-mux,
~26.4 dB below speech post-mux, honoring explicit low-BGM request & MGL-011) plus subtle tactile
rep/cue SFX and a resonant spark closing landing (MGL-006).
Run: .venv/bin/python projects/fitness/series-gym-101/hamstrings-training-guide/audio/generate_bed_and_sfx.py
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


def tops(at, per, n, frac=0.42):
    return [at + frac * per + k * per for k in range(n)]


E = [(0.1, 'pop')]
E += [(t, 'rep') for t in tops(0.0, 3.4, 3)]
E += [(C['s1_mid'] + 0.7 + k * 0.18, 'tick') for k in range(4)]

# s2 two-joint anatomy
E += [(C['s2'], 'pop'), (C['s2_two'], 'tick'), (C['s2_short'], 'tick'), (C['s2_pair'], 'pop')]

# s3 Back Squat contrast
E += [(C['s3'], 'pop'), (C['s3_both'], 'tick'), (C['s3_lab'], 'tick'), (C['s3_help'], 'stamp')]
E += [(t, 'rep') for t in tops(C['s3'] + 0.2, 3.6, 6, 0.45)]

# s4 Romanian Deadlift
E += [(C['s4'], 'pop'), (C['s4_soft'], 'tick'), (C['s4_peak'], 'stamp'), (C['s4_cue'], 'pop')]
E += [(t, 'rep') for t in tops(C['s4'] + 0.2, 3.9, 6, 0.54)]

# s5 Conventional Deadlift
E += [(C['s5'], 'pop'), (C['s5_quad'], 'tick'), (C['s5_lock'], 'stamp'), (C['s5_brace'], 'tick')]
E += [(t, 'rep') for t in tops(C['s5'] + 0.2, 3.8, 6, 0.45)]

# s6 Seated Leg Curl
E += [(C['s6'], 'pop'), (C['s6_flex'], 'tick'), (C['s6_mri'], 'stamp'), (C['s6_cue'], 'tick')]
E += [(t, 'rep') for t in tops(C['s6'] + 0.2, 3.4, 7, 0.35)]

# s7 Blueprint & resonant close (MGL-006)
E += [(C['s7'] + 0.3 + k * 0.18, 'tick') for k in range(4)]
E += [(C['s7_meta'] + 0.3, 'pop'), (C['s7_meta'] + 2.2, 'pop'), (C['s7_meta'] + 4.4, 'pop')]
E += [(C['s7_close'] + 0.8, 'spark')]

E = sorted((max(0.05, t), k) for t, k in E if t < DUR - 0.1)

if __name__ == '__main__':
    print(ss.build(
        HERE.parent,
        duration=DUR,
        events=E,
        mood='playful',
        bgm_track='menu-playful',
        bed_under_voice_db=22.0,
        gains={'rep': 0.42, 'tick': 0.40, 'pop': 0.45, 'stamp': 0.50, 'spark': 0.65}
    ))
