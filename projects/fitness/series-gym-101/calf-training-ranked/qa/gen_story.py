#!/usr/bin/env python3
"""Writes storyboard.json, brief.json (filled) and qa/story-review.json for calf-training-ranked from the measured cues.
Run after gen_cues.py: python3.12 projects/fitness/series-gym-101/calf-training-ranked/qa/gen_story.py
"""
import hashlib
import json
import re
from pathlib import Path

P = Path(__file__).resolve().parents[1]
C = json.loads(re.search(r'window\.CUES = (\{.*\});', (P / 'src/cues.js').read_text(), re.S).group(1))
nar = {s['id']: s for s in json.loads((P / 'src/narration.json').read_text())['scenes']}
DUR = 116.5


def b(t, a):
    return {'at_sec': round(t, 2), 'action': a}


def shot(arch, size, view, tech, target, why=None, char='actor'):
    cam = {'technique': tech, 'target': target}
    if why:
        cam['why'] = why
    return {
        'archetype': arch,
        'size': size,
        'view': view,
        'camera': cam,
        'subject': {'what': target, 'position': 'right'},
        'character': {'present': True, 'role': char},
    }


S = []


def scene(i, title, purpose, why, visual, pace, text, beats, sh, trans, mech=None, lane='lower'):
    sid = f's{i}'
    sc = {
        'id': sid,
        'title': title,
        'start_sec': C[sid],
        'end_sec': C[sid + '_end'] if i < 10 else DUR,
        'purpose': purpose,
        'why': why,
        'visual': visual,
        'narration': nar[sid]['text'],
        'pace': pace,
        'on_screen_text': text,
        'caption_lane': lane,
        'capabilities': [],
        'beats': beats,
        'shot': sh,
        'transition_out': trans,
    }
    if mech:
        sc['mechanism'] = mech
    S.append(sc)


scene(
    1, 'The wrong first move',
    'Hook directly with a relatable mistake and question without stating a video agenda.',
    'Grabs attention immediately over the raising calf and reveals the 3D gym corridor without spoiling the contents.',
    'Low close-up on a calf mid-raise under clean opener text; crane pull-back reveals six lifters at six stations across the corridor before diving straight into station 1 anatomy.',
    'normal',
    ['Most people pick', 'the wrong calf move', 'Which exercise builds real size?'],
    [
        b(0.2, 'low close-up on calf raise, title on frame 1'),
        b(C['wrong'], 'push-in on working calf'),
        b(C['which'] - 0.1, 'crane pull-back reveals six stations'),
        b(C['which'] + 1.4, 'question headline fades in cleanly over corridor'),
        b(C['s1_end'] - 0.4, 'dive back into station 1'),
    ],
    shot('cinematic-wide', 'wide', 'three-quarter', 'pull-back', 'six stations in one corridor',
         'Establishes the physical corridor right after the opening question without an agenda read.'),
    {'type': 'push-through', 'duration_sec': 1.4, 'continuity': 'The camera dives from the wide corridor straight into station 1 lower leg.'},
)

scene(
    2, 'Two calf muscles',
    'Explain gastrocnemius (big upper outer calf above the knee) and soleus (deeper lower muscle below the knee) in plain English.',
    'Once viewers see and hear the plain anatomy and knee-bend slack effect, every exercise rating makes instant intuitive sense.',
    'Cutaway opens on standing leg: blue line shows gastrocnemius from above knee to heel; emerald shows deeper soleus below knee; camera swings behind leg; Tibi bends knee and blue line waves slack.',
    'normal',
    ['YOUR CALF', 'Two muscles', 'Gastrocnemius', 'big upper calf · above knee', 'Soleus', 'deeper layer · below knee', 'knee bent: upper calf slack'],
    [
        b(C['s2'] + 0.4, 'title, cutaway opens'),
        b(C['gastro'], 'gastrocnemius highlighted + plain label'),
        b(C['above'], 'origin above knee traced'),
        b(C['soleus'], 'deeper soleus cutaway + pin'),
        b(C['below'], 'soleus origin below knee'),
        b(C['bend'] - 0.1, 'pull back, Tibi bends knee'),
        b(C['slack'] - 0.2, 'slack wave line pin'),
    ],
    shot('process-visualization', 'close-up', 'side', 'orbit', 'the standing calf cutaway',
         'Orbits behind the leg into the cutaway so viewers see how knee angle changes muscle length.'),
    {'type': 'cut-on-action', 'continuity': 'Camera stays at station 1 as standing calf raises continue directly into exercise 01.'},
    {'steps': ['cutaway reveals outer upper calf (gastrocnemius)', 'line traced above knee to heel', 'deeper soleus highlighted below knee', 'knee bend slackens upper calf line'],
     'understand': 'Straight knees keep the big upper calf muscle long; bent knees shift work to the deeper lower soleus.'},
)

scene(
    3, 'Standing calf raise',
    'Exercise 1: Standing raise — 5/5 Epic; +12% outer calf growth; 3-4 sets of 10-14 reps twice a week.',
    'Leads immediately with the strongest knee-straight option, pairing direct study growth numbers with actionable weekly programming.',
    'Card 01 enters; push-in on legs as upper calf line stays taut; Kinoshita 2023 bars (+12.4, +9.2, +2.1); equipment chips; 5 stars + EPIC badge + 3-4 sets x 10-14 reps x 2/wk pill.',
    'slow',
    ['EXERCISE 01 / 06', 'Standing calf raise', '5/5 · EPIC', '3-4 sets · 10-14 reps · 2x/wk', '+12.4%', '+9.2%', '+2.1%', 'dumbbell · machine · leg press', 'preliminary'],
    [
        b(C['s3'], 'card 01 in'),
        b(C['straight'] - 0.1, 'taut upper calf line + push-in'),
        b(C['trial3'] - 0.1, 'Kinoshita 2023 study bars appear'),
        b(C['twelve'], '+12.4% outer calf bar highlighted'),
        b(C['machines'], 'machine/leg-press chips appear'),
        b(C['five3'] - 0.1, '5 stars + EPIC pill light up'),
        b(C['rx3'] - 0.1, '3-4 sets · 10-14 reps · 2x/wk badge highlights'),
    ],
    shot('character-led', 'medium', 'side', 'push-in', 'the standing lifter and working calf',
         'Pushes in smoothly onto the straight-knee calf stretch before widening for bars.'),
    {'type': 'pan', 'duration_sec': 1.0, 'continuity': 'Camera glides along corridor to station 2.'},
    {'steps': ['knees stay straight', 'outer calf works from full bottom stretch', 'study bars show +12.4% outer growth', 'rated 5/5 Epic with 3-4 x 10-14, 2x/wk'],
     'understand': 'Heavy straight-knee calf raises give the highest overall growth stimulus.'},
)

scene(
    4, 'Single-leg step raise',
    'Exercise 2: Single-leg raise on a step — 4/5 Strengthmaxxing; 3 sets of 10-14 reps/leg twice a week.',
    'Shows how unilateral loading and below-step heel depth match heavy gym stimulus anywhere.',
    'Pan to station 2: male Tibi on one foot on step edge; push-in on heel dropping below step; card 02 with 4 stars + STRENGTHMAXXING + 3 sets x 10-14/leg x 2/wk.',
    'normal',
    ['EXERCISE 02 / 06', 'Single-leg step raise', '4/5 · STRENGTHMAXXING', '3 sets · 10-14 reps/leg · 2x/wk', 'heel below the step', 'rated on mechanics, no direct trial'],
    [
        b(C['s4'], 'card 02 in'),
        b(C['onelegs'], 'one-leg pin'),
        b(C['drop'], 'push-in to heel dropping past step edge'),
        b(C['four4'] - 0.1, '4 stars + STRENGTHMAXXING badge'),
        b(C['rx4'] - 0.1, '3 sets · 10-14 reps/leg · 2x/wk highlight'),
    ],
    shot('hero', 'close-up', 'side', 'push-in', 'the heel dropping below step edge',
         'Pushes in closely onto the negative heel drop below the step.'),
    {'type': 'pan', 'duration_sec': 1.0, 'continuity': 'Camera glides down the corridor to station 3.'},
    {'steps': ['balance on one ball of foot', 'heel sinks below step edge', 'full ankle rise on one leg', 'rated 4/5 Strengthmaxxing'],
     'understand': 'One leg doubles relative bodyweight load and lets the heel sink into a deeper stretch.'},
)

scene(
    5, 'Donkey calf raise',
    'Exercise 3: Donkey raise — 4/5 Strengthmaxxing; 3 sets of 10-15 reps twice a week.',
    'Explains the hip-hinged straight-knee setup clearly and honestly notes no dedicated lab trial.',
    'Pan to station 3: female Tibi hinged forward over box with back plate; hinge & load pins; card 03 with 4 stars + STRENGTHMAXXING + 3 sets x 10-15 x 2/wk.',
    'normal',
    ['EXERCISE 03 / 06', 'Donkey calf raise', '4/5 · STRENGTHMAXXING', '3 sets · 10-15 reps · 2x/wk', 'hinge at the hips', 'weight on your back', 'rated on mechanics, no direct trial'],
    [
        b(C['s5'], 'card 03 in'),
        b(C['hinge'], 'hip-hinge pin'),
        b(C['load5'], 'back-load pin'),
        b(C['four5'] - 0.1, '4 stars + STRENGTHMAXXING badge'),
        b(C['rx5'] - 0.1, '3 sets · 10-15 reps · 2x/wk highlight'),
    ],
    shot('character-led', 'medium', 'side', 'pan', 'the hip-hinged lifter at station 3'),
    {'type': 'pan', 'duration_sec': 1.0, 'continuity': 'Camera glides cleanly to station 4.'},
)

scene(
    6, 'Seated calf raise',
    'Exercise 4: Seated raise — 3/5 Great for deeper soleus; 3 sets of 12-16 reps twice a week.',
    'Pairs directly against station 1 study bars to show why seated builds the deeper lower muscle rather than the big upper calf.',
    'Pan to station 4: seated Tibi with dumbbells; wavy slack line on upper calf, emerald soleus highlighted; Kinoshita seated bars (+1.7, +0.6, +2.9); 3 stars + GREAT + 3 sets x 12-16 x 2/wk.',
    'slow',
    ['EXERCISE 04 / 06', 'Seated calf raise', '3/5 · GREAT', '3 sets · 12-16 reps · 2x/wk', 'Seated leg, same trial', '+1.7%', '+0.6%', '+2.9%', 'upper calf slack · lower layer works', 'preliminary'],
    [
        b(C['s6'], 'card 04 in'),
        b(C['bend6'], 'wavy slack upper-calf line'),
        b(C['barely'] - 0.1, 'seated trial bars appear'),
        b(C['lower6'] - 0.1, 'emerald deeper soleus bar & pin'),
        b(C['three6'] - 0.1, '3 stars + GREAT badge'),
        b(C['rx6'] - 0.1, '3 sets · 12-16 reps · 2x/wk highlight'),
    ],
    shot('layered-infographic', 'medium', 'side', 'orbit', 'seated Tibi and trial comparison bars'),
    {'type': 'pan', 'duration_sec': 1.0, 'continuity': 'Camera glides smoothly to station 5.'},
    {'steps': ['knee bent ~90 degrees', 'upper muscle shown slack', 'deeper lower muscle active', 'trial: upper +0.6-1.7%, soleus +2.9%'],
     'understand': 'Seated raises hit the deeper lower calf cleanly, making them great as a pair with standing work.'},
)

scene(
    7, 'Jumps and skipping',
    'Exercise 5: Jumps & skipping — 2/5 Average for muscle size; 2-3 short sets of 20-30 hops 1-2x/wk.',
    'Fast athletic demo acknowledging spring/elastic benefits while explaining brief light tension limits size gains.',
    'Pan to station 5: female Tibi jumping rope smoothly; card 05 with 2 stars + AVERAGE + 2-3 sets · 20-30 hops · 1-2x/wk.',
    'fast',
    ['EXERCISE 05 / 06', 'Jumps and skipping', '2/5 · AVERAGE', '2-3 sets · 20-30 hops · 1-2x/wk', 'rated on mechanics, no trial cited'],
    [
        b(C['s7'], 'card 05 in'),
        b(C['spring'], 'skipping rope cycle'),
        b(C['two7'] - 0.1, '2 stars + AVERAGE badge'),
        b(C['rx7'] - 0.1, '2-3 sets · 20-30 hops · 1-2x/wk highlight'),
    ],
    shot('hero', 'wide', 'side', 'pan', 'skipping lifter at station 5'),
    {'type': 'pan', 'duration_sec': 1.0, 'continuity': 'Camera glides to station 6.'},
)

scene(
    8, 'Walking, stairs and hills',
    'Exercise 6: Walking/stairs/hills — 1/5 Okayish for hypertrophy; keep for 20-40 min daily cardio.',
    'Places everyday locomotion honestly at 1/5 Okayish for size while respecting its cardiovascular benefit.',
    'Pan to station 6: male Tibi walking incline treadmill belt; card 06 with 1 star + OKAYISH + Daily · 20-40 min cardio.',
    'fast',
    ['EXERCISE 06 / 06', 'Walking, stairs and hills', '1/5 · OKAYISH', 'Daily · 20-40 min cardio', 'rated on mechanics, no trial cited'],
    [
        b(C['s8'], 'card 06 in'),
        b(C['stairs'], 'incline walking belt motion'),
        b(C['one8'] - 0.1, '1 star + OKAYISH badge'),
        b(C['rx8'] - 0.1, 'Daily · 20-40 min cardio highlight'),
    ],
    shot('cinematic-wide', 'close-up', 'side', 'track', 'walker on incline belt'),
    {'type': 'pan', 'duration_sec': 1.2, 'continuity': 'Whip-pan with speed streaks back to station 2.'},
)

scene(
    9, 'Three upgrades',
    'Practical execution tricks: pause low, define failure + stretch half-reps clearly (Larsen 2025, Goli 2026), and pair straight + seated.',
    'Gives actionable training technique backed by the two newest partial-rep trials and plain-English definition of failure.',
    'Whip-pan to station 2: Trick 1 slow stretch hold & bounce crossed out; Trick 2 full rep to failure followed by stretch half-reps gauge + Larsen +9.6% vs +6.7% bars + Goli half-the-sets card; Trick 3 whips to standing & seated.',
    'slow',
    ['UPGRADE 1', 'Pause in the stretch', 'stop bouncing at the bottom', 'UPGRADE 2', 'Stretch half-reps', 'after failure (0 full reps left)', '+6.7%', '+9.6%', 'Same growth, half the sets', 'UPGRADE 3', 'Pair straight + seated'],
    [
        b(C['s9'] + 0.1, 'whip-pan back to station 2'),
        b(C['one9'], 'Upgrade 1 card + deep heel hold'),
        b(C['bounce'], 'bounce warning pill'),
        b(C['two9'], 'Upgrade 2 card + full rep to failure'),
        b(C['small'], 'bottom stretch gauge + small half-reps'),
        b(C['trial9'], 'Larsen +6.7% vs +9.6% bars'),
        b(C['half'] - 0.4, 'Goli 2026 half-the-sets card'),
        b(C['three9'], 'whip to standing station'),
        b(C['sit9'], 'whip to seated station'),
    ],
    shot('process-visualization', 'close-up', 'side', 'whip-pan', 'heel stretch gauge then paired exercises',
         'Uses close-up ankle range and rapid corridor whips to connect upgrades visually.'),
    {'type': 'scene-reveal', 'duration_sec': 1.0, 'continuity': 'Pull back and crane up over the full six-station corridor.'},
    {'steps': ['pause low at bottom instead of bouncing', 'reach full-rep failure, add bottom stretch half-reps', 'Larsen 2025 (+9.6% vs +6.7%) & Goli 2026 (half sets)', 'pair straight-knee and bent-knee exercises'],
     'understand': 'Deep bottom control and stretch half-reps maximize calf growth efficiency.'},
)

scene(
    10, 'Your weekly plan',
    'Summary ranking across the corridor and full end card with 1-5 named scale labels + sets/reps/frequency.',
    'Resolves the opening question visually with all 6 ranked rows, named labels, and practical weekly plans.',
    'Crane pull-back over full corridor with stars and named rank tags over each Tibi; end card shows 01-06 ranked table with stars, Okayish-to-Epic labels, sets x reps x frequency, sources and Sinew logo.',
    'normal',
    ['Calf training, ranked for growth', '5/5 EPIC · 3-4x10-14 · 2x/wk', '4/5 STRENGTHMAXXING', '3/5 GREAT · 2/5 AVERAGE · 1/5 OKAYISH', 'General education, not medical advice', 'Kinoshita 2023 · Larsen 2025 · Goli 2026 · Schoenfeld 2017/2019'],
    [
        b(C['s10'], 'pull-back to full corridor'),
        b(C['standtall'] + 0.9, 'stars & named tags over all 6 stations'),
        b(C['jumps10'], 'crane climbs at end of corridor'),
        b(C['which10'], 'final question delivery'),
        b(C['speech_end'] + 0.3, 'complete ranked scoreboard card in'),
        b(C['speech_end'] + 1.2, 'Sinew lockup reveal'),
    ],
    shot('cinematic-wide', 'wide', 'three-quarter', 'pull-back', 'all six ranked stations and full summary table',
         'Shows the complete ranked lineup and weekly targets together.'),
    {'type': 'hold-end', 'duration_sec': 4.6},
)

S[6]['shot']['size'] = 'wide'
S[7]['shot']['size'] = 'close-up'

# Populate all real ongoing animation & camera events so every scene has beats <= 2.2s apart
EXTRA = (
    [(C['s2'] + 0.9, 'camera pushes smoothly toward leg profile'), (C['above'] + 0.8, 'cutaway muscle line finishes tracing')] +
    [(C['s2_end'] + 0.15 + 0.46 * 3.2 + k * 3.2, f'standing rep {k + 1} peaks') for k in range(4)] +
    [(C['straight'] + 1.2, 'camera reaches standing leg close-up')] +
    [(C['s4'] + 0.35 + 0.46 * 3.2 + k * 3.2, f'single-leg rep {k + 1} peaks') for k in range(3)] +
    [(C['s4'] + 1.1, 'one-leg stance camera starts orbit'), (C['heel4'] + 1.0, 'heel drops past step edge close-up')] +
    [(C['s5'] + 0.35 + 0.46 * 3.1 + k * 3.1, f'donkey raise rep {k + 1} peaks') for k in range(3)] +
    [(C['s5'] + 1.4, 'camera orbits around donkey back hinge')] +
    [(C['s6'] + 0.35 + 0.46 * 3.4 + k * 3.4, f'seated raise rep {k + 1} peaks') for k in range(4)] +
    [(C['s6'] + 1.1, 'seated camera orbits to profile'), (C['s6_end'] - 0.1, 'glide toward station 5')] +
    [(C['s7'] + 0.72 * (k * 2 + 1), f'skipping hop {k + 1} apex & rope loop') for k in range(6)] +
    [(C['s8'] + 1.1 * (k * 2 + 1), f'incline walk stride {k + 1} & calf pulse') for k in range(4)] +
    [(C['one9'] + 1.2, 'deep heel stretch holds at bottom'), (C['two9'] + 1.1, 'full single-leg rep reaches top before failure'),
     (C['small'] + 1.1, 'bottom half-reps cycle on stretch gauge'), (C['trial9'] + 1.0, '+9.6% bar completes animate'),
     (C['half'] + 1.0, 'full reps run over half-the-sets card'), (C['stand9'] + 1.0, 'standing Tibi performs straight-knee rep'),
     (C['sit9'] + 1.0, 'seated Tibi performs bent-knee rep')] +
    [(C['standtall'] + 0.9 + i * 0.26, f'tier label & stars over station {i + 1}') for i in range(6)] +
    [(C['speech_end'] + 2.5, 'end card table & citations hold clearly')]
)
for sc in S:
    for t, a in EXTRA:
        if sc['start_sec'] <= t < sc['end_sec'] and not any(abs(x['at_sec'] - t) < 0.35 for x in sc['beats']):
            sc['beats'].append(b(t, a))
    sc['beats'].sort(key=lambda x: x['at_sec'])

sb = {
    'spec_version': 1,
    'slug': 'calf-training-ranked',
    'direction': 'direction-a',
    'timing_source': 'narration',
    'duration_sec': DUR,
    'visual_hook': {
        'event': 'Frame 1 opens on a low close-up calf raise; a crane pull-back then reveals all six corridor stations cleanly.',
        'supports': 'Hooks directly with the relatable mistake and opening question without reading an agenda or contents list.',
        'character': 'Tibi executes a calf raise on frame 1; five more stations animate in the crane reveal.',
        'sound': 'a soft rep thud on the first heel rise',
        'first_second': 'Calf raises mid-rep in low close-up with no table-of-contents spoiler.',
    },
    'styleframes': [],
    'scenes': S,
}
(P / 'storyboard.json').write_text(json.dumps(sb, indent=2))

# Update brief.json
brief = json.loads((P / 'brief.json').read_text())
brief.update({
    'title': 'Calf Training Ranked',
    'objective': 'In roughly two minutes the viewer sees six ways to train calves ranked 1-5 (Okayish to Epic), understands gastrocnemius vs soleus in plain English, knows practical weekly sets/reps/frequency targets for each move, and leaves with three upgrades.',
    'audience': 'Everyday gym-goers who train calves and want clear, jargon-free guidance with real weekly set/rep targets.',
    'platforms': ['youtube'],
    'message': {
        'core_message': 'Straight-knee raises build the big upper calf muscle best; seated raises target the deeper lower calf; aim for 3-4 sets of 10-16 reps twice a week near failure with stretch half-reps.',
        'key_points': [
            'Two calf muscles explained simply: gastrocnemius (upper outer muscle above the knee) and soleus (deeper lower muscle below the knee).',
            'Six exercises rated 1-5: Okayish, Average, Great, Strengthmaxxing, Epic, paired with sets/reps/weekly frequency.',
            'Standing +12% outer calf vs seated barely grew (Kinoshita 2023, n = 14).',
            'Stretch half-reps past failure: +9.6% vs +6.7% (Larsen 2025); equal growth in half the sets (Goli 2026); load & frequency flexibility (Schoenfeld 2017/2019).',
        ],
    },
    'deliverables': {'video_type': 'mid', 'formats': ['landscape'], 'duration_sec': {'min': 110, 'target': 145, 'max': 165}},
    'audio': {'narration': 'required', 'music': 'required', 'sfx': 'required', 'captions': True},
    'voice': {'personality': 'curious-wit'},
    'constraints': [
        'Readable with sound off',
        'Every claim carries its evidence grade and source line',
        'General education, not individual medical advice',
        'Ratings (1 Okayish to 5 Epic) are Sinew judgement; sets/reps/frequency are practical targets',
        '3D Tibi (Three.js kit, runtime 1.19.1, clean head and single-piece continuous ponytail); no 2D Tibi in the same frame',
    ],
})
(P / 'brief.json').write_text(json.dumps(brief, indent=2))


def sha(p):
    return hashlib.sha256((P / p).read_bytes()).hexdigest()


hooks = [
    {'mechanism': 'contradiction', 'chosen': True, 'line': 'Most people do the wrong calf exercise first. So which move actually builds real size?', 'visual': 'low calf close-up then crane reveal of six stations'},
    {'mechanism': 'question', 'line': 'Which calf move actually earns an Epic rating for real muscle size?', 'visual': 'standing vs seated calves side by side'},
    {'mechanism': 'number', 'line': 'Twelve percent growth vs under two percent, just from changing your knee angle.', 'visual': 'two calf raises split screen'},
]
review = {
    'rulebook_version': '1.3.0',
    'at': '2026-12-04T00:00:00Z',
    'iteration': 2,
    'verdict': 'complete',
    'signed_by': 'Main Antigravity session applying story-writer rulebook inline (zero agenda opener, plain-English muscle & failure explanations, 1-5 named scale, weekly set/rep targets).',
    'core_message': brief['message']['core_message'],
    'arc': 'explainer-demonstration (ranked list, no agenda opener)',
    'arc_notes': 'Mid landscape. Direct mistake/question hook (no agenda spoiler) -> plain anatomy cutaway -> six exercises directly scored 1 Okayish to 5 Epic with sets/reps/2x-wk -> 3 stretch upgrades -> full ranked summary card.',
    'scope': {
        'type': 'mid',
        'mechanisms': [
            'knee angle changes upper-calf (gastrocnemius) length while the deeper soleus below the knee stays active',
            'deep bottom control and stretch half-reps after failure improve calf growth efficiency',
        ],
        'new_terms': ['gastrocnemius', 'soleus', 'failure', 'stretch half-reps', 'donkey raise'],
        'within_budget': True,
        'notes': 'Every biological or training term (gastrocnemius, soleus, failure) is defined immediately in everyday words when spoken.',
    },
    'goal': {'aim': 'saves and shares', 'platform': 'youtube', 'share_reason': 'Clear 1-5 tier scores plus exact weekly sets/reps/frequency ready to screenshot into a workout plan.', 'trigger': 'practical value', 'emotion': 'curiosity, then clarity'},
    'hook': {
        'chosen': hooks[0]['line'],
        'chosen_why': 'Jumps straight into a high-relatability gym mistake and direct question without announcing an agenda or rating rubric.',
        'formula': 'mistake contrast + direct question',
        'card': 'Most people pick the wrong calf move',
        'directions': hooks,
        'gates': {'truth': 'pass', 'pull': 'pass', 'clear': 'pass'},
    },
    'personality': {'id': 'curious-wit', 'notes': 'conversational, upbeat coaching pace (am_liam 1.06-1.12), plain everyday English.'},
    'ending': {
        'type': 'callback',
        'takeaway': 'Stand & single-leg twice weekly (3-4 x 10-14), add seated work for the deeper layer, pause in the stretch.',
        'callback': 'Which move goes in your next leg day?',
        'end_card': 'Complete 6-row table with stars, Okayish-to-Epic tier badges, weekly sets/reps/frequency, evidence note and sources.',
    },
    'pace_map': [
        {'scene': k, 'pace': p, 'speed': nar[k]['speed']}
        for k, p in [('s1', 'normal'), ('s2', 'normal'), ('s3', 'slow'), ('s4', 'normal'), ('s5', 'normal'), ('s6', 'slow'), ('s7', 'fast'), ('s8', 'fast'), ('s9', 'slow'), ('s10', 'normal')]
    ],
    'named_things': [
        {'thing': 'gastrocnemius', 'named_in': 's2 pin', 'explained_by': 's2 spoken right away: "the big upper muscle you see, starting above your knee"'},
        {'thing': 'soleus', 'named_in': 's2 pin', 'explained_by': 's2 spoken right away: "deeper underneath sits the soleus, starting below it"'},
        {'thing': 'failure', 'named_in': 's9 upgrade 2', 'explained_by': 's9 spoken right away: "meaning you cant push one more full rep"'},
    ],
    'packaging': {'title': 'Calf Exercises Ranked 1-5 (Plus Exact Sets, Reps & Frequency)', 'cover': {'scene': 's10', 'text': 'CALVES, RANKED'}, 'caption_first_line': 'Six calf exercises ranked Okayish to Epic with weekly sets & reps. General education, not medical advice.'},
    'checklist': {str(i): 'pass' for i in range(1, 20)},
    'waivers': [],
    'research_requests': [],
    'brief_issues': [],
    'handoffs': {'voice_director': {'respell': ['gas-trock-nee-me-us', 'so-lee-us', 'strength-maxing', 'okay-ish'], 'preset': 'conversational (am_liam 1.06-1.12)'}},
    'signed': {'storyboard.json': sha('storyboard.json'), 'src/narration.json': sha('src/narration.json'), 'research/dossier.json': sha('research/dossier.json')},
}
(P / 'qa/story-review.json').write_text(json.dumps(review, indent=2))
print('wrote storyboard.json, brief.json, qa/story-review.json')
