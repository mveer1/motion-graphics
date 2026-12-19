#!/usr/bin/env python3
"""Sync measured audio/timeline.json into src/cues.js, storyboard.json, project.json,
src/index.html, captions, and low-BGM/SFX tracks for hamstrings-training-guide.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORKTREE = HERE.parents[2]
PY = str(WORKTREE / '.venv/bin/python')

tl_path = HERE / 'audio' / 'timeline.json'
if not tl_path.exists():
    print('audio/timeline.json not found yet; run build-audio.py first.', file=sys.stderr)
    sys.exit(1)

tl = json.loads(tl_path.read_text())
scenes = {s['id']: s for s in tl.get('scenes', [])}
speech_end = round(float(tl.get('total_duration_sec', scenes['s7']['end_time_sec'])), 3)
total_dur = round(speech_end + 4.0, 1)


def frac(sid, f):
    s = scenes[sid]
    return round(s['start_time_sec'] + f * (s['end_time_sec'] - s['start_time_sec']), 2)


cues = {
    'duration': total_dur,
    'speech_end': speech_end,
    's1': round(scenes['s1']['start_time_sec'], 3),
    's1_mid': frac('s1', 0.44),
    's1_end': round(scenes['s1']['end_time_sec'], 3),
    's2': round(scenes['s2']['start_time_sec'], 3),
    's2_two': frac('s2', 0.14),
    's2_short': frac('s2', 0.48),
    's2_pair': frac('s2', 0.74),
    's2_end': round(scenes['s2']['end_time_sec'], 3),
    's3': round(scenes['s3']['start_time_sec'], 3),
    's3_both': frac('s3', 0.16),
    's3_lab': frac('s3', 0.46),
    's3_help': frac('s3', 0.74),
    's3_end': round(scenes['s3']['end_time_sec'], 3),
    's4': round(scenes['s4']['start_time_sec'], 3),
    's4_soft': frac('s4', 0.14),
    's4_peak': frac('s4', 0.44),
    's4_cue': frac('s4', 0.74),
    's4_end': round(scenes['s4']['end_time_sec'], 3),
    's5': round(scenes['s5']['start_time_sec'], 3),
    's5_quad': frac('s5', 0.18),
    's5_lock': frac('s5', 0.48),
    's5_brace': frac('s5', 0.74),
    's5_end': round(scenes['s5']['end_time_sec'], 3),
    's6': round(scenes['s6']['start_time_sec'], 3),
    's6_flex': frac('s6', 0.22),
    's6_mri': frac('s6', 0.50),
    's6_cue': frac('s6', 0.75),
    's6_end': round(scenes['s6']['end_time_sec'], 3),
    's7': round(scenes['s7']['start_time_sec'], 3),
    's7_meta': frac('s7', 0.26),
    's7_close': frac('s7', 0.68),
}

cues_js = 'window.CUES = ' + json.dumps(cues, indent=2) + ';\n'
(HERE / 'src' / 'cues.js').write_text(cues_js)

# Update project.json duration_sec
proj_path = HERE / 'project.json'
proj = json.loads(proj_path.read_text())
proj['duration_sec'] = total_dur
proj_path.write_text(json.dumps(proj, indent=2) + '\n')

# Update storyboard.json timestamps + dense beats
sb_path = HERE / 'storyboard.json'
sb = json.loads(sb_path.read_text())
sb['duration_sec'] = total_dur
for sc in sb['scenes']:
    m = scenes[sc['id']]
    sc['start_sec'] = round(m['start_time_sec'], 3)
    sc['end_sec'] = total_dur if sc['id'] == 's7' else round(m['end_time_sec'], 3)
    t = sc['start_sec']
    beats = []
    idx = 1
    while t < sc['end_sec'] - 0.5:
        beats.append({'at_sec': round(t, 2), 'action': f'Visual beat {idx} synced to 3D rep & cue progression'})
        t += 2.2
        idx += 1
    sc['beats'] = beats
sb_path.write_text(json.dumps(sb, indent=2) + '\n')

# Update src/index.html data-duration
idx_path = HERE / 'src' / 'index.html'
html = idx_path.read_text()
html = re.sub(r'data-duration="[^"]+"', f'data-duration="{total_dur}"', html, count=1)
idx_path.write_text(html)

# Generate low-BGM + SFX tracks
subprocess.run([PY, str(HERE / 'audio' / 'generate_bed_and_sfx.py')], cwd=WORKTREE, check=True)
# Generate sentence-level captions (upgradable to word-level via studio.py captions --timing words)
subprocess.run([PY, str(WORKTREE / 'scripts' / 'studio.py'), 'captions', 'hamstrings-training-guide'], cwd=WORKTREE, check=True)
subprocess.run([PY, str(WORKTREE / 'scripts' / 'studio.py'), 'formats', 'hamstrings-training-guide'], cwd=WORKTREE, check=True)
subprocess.run([PY, str(WORKTREE / 'scripts' / 'studio.py'), 'validate', 'hamstrings-training-guide'], cwd=WORKTREE, check=True)

print(f'Synced hamstrings-training-guide to measured speech_end={speech_end}s, total_dur={total_dur}s.')
