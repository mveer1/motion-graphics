#!/usr/bin/env python3
"""Low-volume BGM and subtle micro-SFX for shoulder-training-guide via sinew_sound.py.

Honors explicit user requirement ("Low BGM volume") and MGL-011:
Uses curated zero-vocal Openverse BGM calibrated 23.5 dB below speech pre-mux (~27.5 dB below speech post-mux),
plus subtle tactile rep/cue SFX and a resonant spark close (MGL-006).
Run: .venv/bin/python projects/fitness/series-gym-101/shoulder-training-guide/audio/generate_bed_and_sfx.py
"""
import importlib.util
import json
import re
import subprocess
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


def tops(at, per, n, frac=0.40):
    return [at + frac * per + k * per for k in range(n)]


E = [(0.1, 'pop')]
E += [(t, 'rep') for t in tops(0.0, 3.4, 3)]
E += [(C['s1_mid'] + 0.6 + k * 0.18, 'tick') for k in range(4)]

# s2 three-head deltoid anatomy
E += [(C['s2'], 'pop'), (C['s2_front'], 'tick'), (C['s2_side'], 'tick'), (C['s2_rear'], 'tick'), (C['s2_three'], 'pop')]

# s3 Seated dumbbell overhead press
E += [(C['s3'], 'pop'), (C['s3_emg'], 'tick'), (C['s3_seat'], 'tick'), (C['s3_vert'], 'stamp')]
E += [(t, 'rep') for t in tops(C['s3'] + 0.2, 3.4, 6, 0.42)]

# s4 Form fix: lower-back arch
E += [(C['s4'], 'pop'), (C['s4_arch'], 'tick'), (C['s4_incline'], 'stamp'), (C['s4_ribs'], 'pop')]
E += [(t, 'rep') for t in tops(C['s4'] + 0.2, 3.4, 5, 0.40)]

# s5 Dumbbell lateral raise
E += [(C['s5'], 'pop'), (C['s5_debate'], 'tick'), (C['s5_trial'], 'stamp'), (C['s5_cue'], 'tick')]
E += [(t, 'rep') for t in tops(C['s5'] + 0.2, 3.4, 6, 0.42)]

# s6 Chest-supported rear-delt fly
E += [(C['s6'], 'pop'), (C['s6_rows'], 'tick'), (C['s6_grip'], 'stamp'), (C['s6_sweep'], 'tick')]
E += [(t, 'rep') for t in tops(C['s6'] + 0.2, 3.4, 6, 0.42)]

# s7 Blueprint & resonant close (MGL-006)
E += [(C['s7'] + 0.3 + k * 0.18, 'tick') for k in range(4)]
E += [(C['s7_meta'] + 0.3, 'pop'), (C['s7_meta'] + 2.2, 'pop'), (C['s7_meta'] + 4.4, 'pop')]
E += [(C['s7_close'] + 0.8, 'spark')]

E = sorted((max(0.05, t), k) for t, k in E if t < DUR - 0.1)

if __name__ == '__main__':
    res = ss.build(
        HERE.parent,
        duration=DUR,
        events=E,
        mood='playful',
        bgm_track='menu-playful',
        bed_under_voice_db=26.5,
        gains={'rep': 0.38, 'tick': 0.36, 'pop': 0.42, 'stamp': 0.46, 'spark': 0.62}
    )
    # Extra -4.0 dB trim so BGM sits ~23 LU below integrated speech (~27.7 dB below active-speech RMS) post-mux (volume=0.6)
    extra_trim_db = -4.0
    bgm = HERE / 'bgm.wav'
    tmp = HERE / 'bgm.trim.wav'
    subprocess.run([
        'ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-i', str(bgm),
        '-af', f'volume={extra_trim_db:.1f}dB', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', str(tmp)
    ], check=True)
    tmp.replace(bgm)
    res['extra_trim_db'] = extra_trim_db
    print(res)
