#!/usr/bin/env python3
"""PROVISIONAL BGM & SFX builder for masked-strength-fitness-fatigue (series-gym-advanced).

DO NOT RUN ON 8 GB HOST before VoiceStudio voxcpm2 synthesis produces audio/narration-full.wav
and audio/words.json on the 16 GB Mac. Once measured word times exist:
  1. Snap event timestamps in E to real word times from src/cues.js.
  2. Run: .venv/bin/python projects/fitness/series-gym-advanced/masked-strength-fitness-fatigue/audio/generate_bed_and_sfx.py
  3. Zero transition whooshes; post-mux BGM sits 24-28 LU below speech (MGL-011).
"""
import importlib.util
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
spec = importlib.util.spec_from_file_location('sinew_sound', ROOT / '.claude/skills/fitness/scripts/sinew_sound.py')
ss = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ss)

C = json.loads(re.search(r'window\.CUES = (\{.*\});', (HERE.parent / 'src' / 'cues.js').read_text(), re.S).group(1))
DUR = json.loads((HERE.parent / 'project.json').read_text())['duration_sec']
END = C['speech_end']

# Replace provisional scene-start anchors with word-snapped timestamps after Whisper alignment.
E = [(0.15, 'tick')]
for k, v in sorted(C.items()):
    if k.startswith('s') and k[1:].isdigit() and float(v) > 0:
        E.append((float(v), 'pop' if k in ('s2', 's4', 's6') else 'tick'))
E.append((END, 'spark'))

if __name__ == '__main__':
    if not (HERE / 'narration-full.wav').exists():
        raise SystemExit('narration-full.wav missing — synthesize with VoiceStudio voxcpm2 on 16 GB host first.')
    print(ss.build(
        HERE.parent,
        duration=DUR,
        events=E,
        mood='electronic',
        bgm_track='pinecone-ambient',
        bed_under_voice_db=22.0,
        sfx_peak=0.16,
        fade_out=1.8,
        gains={'tick': 0.45, 'pop': 0.55, 'spark': 0.75},
    ))
