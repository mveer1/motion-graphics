#!/usr/bin/env python3
"""Bed and SFX for lifting-faster-runner, from the Sinew sound identity (.claude/skills/fitness/scripts/sinew_sound.py).

Event times are looked up in the measured words (audio/words.json), with the same phrases the composition's cues use
(src/ch1.js ... ch5.js), so a sound lands on the word that triggers its picture. Original and deterministic.
Run: .venv/bin/python projects/lifting-faster-runner/audio/generate_bed_and_sfx.py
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

WORDS = json.load(open(HERE / 'words.json'))['scenes']
TIMELINE = {s['id']: s for s in json.load(open(HERE / 'timeline.json'))['scenes']}
norm = lambda t: re.sub(r'[^a-z0-9]', '', t.lower())


def at(scene, phrase, off=0.0, nth=1):
    """Onset of a spoken phrase inside a scene, plus an offset (seconds)."""
    want = [norm(w) for w in phrase.split()]
    ws = WORDS[scene]
    have = [norm(w['text']) for w in ws]
    hits = [i for i in range(len(have) - len(want) + 1) if have[i:i + len(want)] == want]
    if len(hits) < nth:
        raise SystemExit(f'phrase not found in {scene}: {phrase!r}')
    return round(ws[hits[nth - 1]]['start'] + off, 2)


def start(scene, off=0.0):
    return round(TIMELINE[scene]['start_time_sec'] + off, 2)


E = []
# ch1: same pace, different fuel bill
E += [(0.15, 'pop'), (at('s1', 'burns less', -0.3), 'pulse'), (at('s1', 'heavy strength', -0.1), 'pop'), (at('s1', 'heavy strength', 0.9), 'tick')]
E += [(at('s2', 'running economy', -0.1), 'pop'), (at('s2', 'hold a pace', -0.7), 'tick'), (at('s2', 'same engine'), 'pop'), (at('s2', 'fuel bills', -0.2), 'tick')]
E += [(at('s3', 'key factor'), 'pop'), (at('s3', 'Chemistry'), 'tick'), (at('s3', 'lungs'), 'tick'), (at('s3', 'mechanics'), 'tick'), (at('s3', 'nerves'), 'tick'), (at('s3', 'change with training', 0.9), 'pop')]
E += [(at('s4', 'Can time'), 'tick'), (at('s4', 'make every'), 'tick'), (at('s4', 'cost less'), 'tick'), (at('s4', 'Reviews of dozens', 0.2), 'pop')]
E += [(at('s5', 'what a stride'), 'tick'), (at('s5', 'what the trials'), 'tick'), (at('s5', 'which kind'), 'tick'), (at('s5', 'how far'), 'tick')]
# ch2: every stride is a one-leg hop
E += [(start('s6', 0.3), 'swell'), (at('s6', 'force plate', -0.1), 'pop'), (at('s6', 'rising speeds', -0.4), 'tick'), (at('s6', 'two and a half', 0.9), 'pop')]
E += [(at('s7', 'bounces', 0.2), 'tick'), (at('s7', 'foot lands'), 'tick'), (at('s7', 'On the way off'), 'tick'), (at('s7', 'coiled spring'), 'pulse')]
E += [(at('s8', 'half and three quarters'), 'tick'), (at('s8', 'faster you run'), 'tick'), (at('s8', 'faster you run', 0.9), 'pop')]
E += [(at('s9', 'make force', -0.2), 'pop'), (at('s9', 'give energy back', -0.2), 'pop'), (at('s9', 'spring work better', 0.5), 'pop')]
E += [(at('s10', 'a picture', -0.1), 'tick'), (at('s10', 'a mask', -0.1), 'pop'), (at('s10', 'a mask', 0.9), 'tick')]
# ch3: what the trials found
E += [(start('s11', 0.3), 'swell'), (at('s11', 'twenty studies', -0.1), 'pop'), (at('s11', 'two to eight', -0.3), 'tick'), (at('s11', 'not every time', 0.5), 'pop')]
E += [(at('s12', 'meta-analysis', 0.1), 'pop'), (at('s12', 'small gain', -0.4), 'tick'), (at('s12', 'large one', -0.5), 'tick'), (at('s12', 'treat that as', 0.5), 'pop')]
E += [(at('s13', 'seventeen', -0.1), 'pop'), (at('s13', 'Eight added'), 'tick'), (at('s13', 'four sets'), 'tick'), (at('s13', 'Three times'), 'tick'), (at('s13', 'eight weeks'), 'tick')]
E += [(at('s14', 'five percent', -0.3), 'pop'), (at('s14', 'about a fifth', -0.9), 'pop'), (at('s14', 'Engine size'), 'tick'), (at('s14', 'body weight'), 'tick')]
E += [(at('s15', 'fair worry', 0.5), 'tick'), (at('s15', 'But the broad', -0.15), 'stamp'), (at('s15', 'body composition', 0.2), 'pop')]
E += [(at('s16', 'One idea'), 'tick'), (at('s16', 'sixteen percent', -0.2), 'tick'), (at('s16', 'running cost fell', -0.2), 'tick'), (at('s16', 'not a settled', 0.5), 'pop')]
# ch4: which kind of lifting
E += [(start('s17', 0.3), 'swell'), (at('s17', 'heavy loads', -0.1), 'tick'), (at('s17', 'lighter loads', -0.1), 'tick'), (at('s17', 'jumping drills', -0.1), 'tick'), (at('s17', 'isometric holds', -0.2), 'tick'), (at('s17', 'work the same', -0.2), 'pop')]
E += [(at('s18', 'Heavy lifting came'), 'tick'), (at('s18', 'trivial one', -0.3), 'tick'), (at('s18', 'includes no effect', -0.2), 'pop')]
E += [(at('s19', 'near-maximal'), 'tick'), (at('s19', 'ninety percent', -0.3), 'pop'), (at('s19', 'one-rep max', -0.4), 'pop'), (at('s19', 'longer programmes'), 'tick')]
E += [(at('s20', 'added running speed', 0.3), 'tick'), (at('s20', 'Jumps helped', -0.3), 'tick'), (at('s20', 'Heavy lifting helped'), 'tick'), (at('s20', 'Lighter loads', 1.0), 'pop')]
E += [(at('s21', 'results clash', 0.1), 'pulse'), (at('s21', 'big gains', -0.2), 'tick'), (at('s21', 'saw none', -0.2), 'tick'), (at('s21', 'Heavy means', -0.1), 'pop')]
E += [(at('s22', 'two or three', 0.5), 'tick'), (at('s22', 'eight to twelve', -0.2), 'tick'), (at('s22', 'what was tested'), 'pop'), (at('s22', 'not a prescription', -0.1), 'pop')]
# ch5: the catches
E += [(start('s23', 0.3), 'swell'), (at('s23', 'meta-analysis', 0.5), 'tick'), (at('s23', 'adding running', -0.2), 'tick'), (at('s23', 'More endurance', -0.1), 'pop')]
E += [(at('s24', 'measures strength'), 'pop'), (at('s24', 'race times', -0.2), 'tick'), (at('s24', 'trade-off'), 'tick')]
E += [(at('s25', 'six to twenty-four', -0.3), 'tick'), (at('s25', 'trained runners', -0.2), 'tick'), (at('s25', 'Quality scores', -0.1), 'tick'), (at('s25', 'not every study', -0.1), 'pop')]
E += [(at('s26', 'about beginners', -0.1), 'pop'), (at('s26', 'over years', -0.1), 'pop'), (at('s26', "what's right for", -0.1), 'pulse')]
E += [(at('s27', 'back to our two runners', 0.6), 'tick'), (at('s27', 'small to moderate', -0.1), 'pop'), (at('s27', 'sometimes larger', -0.1), 'tick'), (at('s27', 'never guaranteed', 0.7), 'pop')]
E += [(at('s28', 'general education', 0.2), 'pop'), (at('s28', 'qualified professional', 1.0), 'spark')]

SECTIONS = [(0.0, 'home'), (start('s6'), 'lift'), (start('s11'), 'turn'), (start('s17'), 'lift'), (start('s23'), 'turn'), (start('s27'), 'home')]

if __name__ == '__main__':
    dur = json.load(open(HERE / 'timeline.json'))['total_duration_sec']
    print(ss.build(HERE.parent, duration=dur, events=E, sections=SECTIONS, gains={'tick': 0.45, 'pop': 0.6}))
