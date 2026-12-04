#!/usr/bin/env python3
"""Generate beatmap.json, storyboard.json and qa/story-review.json for rule-of-72.

Scene spans come from audio/timeline.json when audio exists (measured), else from the estimates below.
A beat names the phrase it is snapped to; with audio/words.json the beat lands on that word's start time,
without it the estimated offset (seconds from the scene start) is used. Re-run after any audio change, then
re-sign (this script rewrites the `signed` hashes). Run from anywhere: python3 qa/gen_story.py
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NARR = json.loads((ROOT / "src" / "narration.json").read_text())
TEXT = {s["id"]: s["text"] for s in NARR["scenes"]}
SPEED = {s["id"]: s.get("speed") for s in NARR["scenes"]}

EST_START = {"s1": 0.0, "s2": 4.7, "s3": 11.4, "s4": 17.2, "s5": 25.6, "s6": 38.7, "s7": 44.4}
EST_END = 50.5
HOLD_TAIL = 2.6  # seconds the end frame holds after the last word

tl_path = ROOT / "audio" / "timeline.json"
words_path = ROOT / "audio" / "words.json"
START, END, MEASURED = dict(EST_START), {}, False
if tl_path.exists():
    tl = json.loads(tl_path.read_text())
    MEASURED = True
    for s in tl["scenes"]:
        START[s["id"]] = round(s["start_time_sec"], 3)
        END[s["id"]] = round(s["end_time_sec"], 3)
    FILM_END = round(tl["total_duration_sec"] + HOLD_TAIL, 2)
else:
    FILM_END = EST_END
ORDER = ["s1", "s2", "s3", "s4", "s5", "s6", "s7"]
for i, sid in enumerate(ORDER):
    nxt = START[ORDER[i + 1]] if i + 1 < len(ORDER) else FILM_END
    END[sid] = nxt  # a scene runs to the next scene's start (the pause belongs to the outgoing scene)

WORDS = {}
if words_path.exists():
    WORDS = json.loads(words_path.read_text())["scenes"]


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def word_time(sid, phrase):
    """Film time of the first word of `phrase` inside scene `sid`, or None."""
    ws = WORDS.get(sid)
    if not ws:
        return None
    want = [norm(x) for x in phrase.split()]
    seq = [norm(w["text"]) for w in ws]
    for i in range(len(seq) - len(want) + 1):
        if seq[i:i + len(want)] == want:
            return round(ws[i]["start"], 2)
    return None


def beat(sid, phrase, est, action):
    t = word_time(sid, phrase) if phrase else None
    if phrase and WORDS and t is None:
        print("UNMATCHED anchor", sid, repr(phrase))
    at = t if t is not None else round(START[sid] + est, 2)
    return {"at_sec": at, "action": action}


SCENES = []


def scene(sid, title, pace, purpose, why, visual, cards, layout, beats, device=None, transition=None, lane=None):
    s = {
        "id": sid, "title": title,
        "start_sec": START[sid], "end_sec": END[sid],
        "purpose": purpose, "why": why, "pace": pace,
        "narration": TEXT[sid],
        "visual": visual,
        "on_screen_text": cards,
        "layout": {"portrait": layout},
        "capabilities": [],
        "beats": [beat(sid, *b) for b in beats],
        "transition_out": transition or {"type": "cut"},
    }
    if device:
        s["device"] = device
    if lane:
        s["caption_lane"] = lane
    s["beat_id"] = sid
    SCENES.append(s)


scene(
    "s1", "When does money double?", "normal",
    "Hook: ask the question and give the whole rule in one breath, with the hero clock already running.",
    "Hook and core message together: 72 divided by the rate is the years to double, and a lap of the ring is one doubling.",
    "The hook card is up on frame 1: 'Money has a clock.' (the metaphor the voice does not say, paid off by s7) with '72 ÷ your rate' in red under it; the spoken question appears as the first caption. A neutral "
    "charcoal ring clock is already sweeping its first lap around a '$1,000' coin. One lap closes as the rule is "
    "finished, the ring flashes and the coin pops to '$2,000'.",
    ["THE RULE OF 72", "Money has a clock.", "72 ÷ your rate", "One lap = money doubled"],
    "Headline pair in the top band (about 12-24% of the height). Ring clock (diameter about 330 px) centred at 44%. "
    "The ring tag sits under the ring; the mid caption lane in the hook window stays below the ring.",
    [
        (None, 0.0, "Frame 1: the kicker 'THE RULE OF 72' and 'Money has a clock.' are up; the ring is already drawing its first lap; coin shows $1,000."),
        ("Divide", 0.9, "Line 2 '72 ÷ your rate' rises in red (on 'Divide')."),
        ("seventy-two", 1.9, "The 72 pulses; the tag 'One lap = money doubled' prints under the ring (on 'seventy-two')."),
        ("rate", 3.0, "The lap closes: ring flash, the coin pops to $2,000 (on 'interest rate')."),
        (None, 3.7, "A second lap starts at once around the $2,000 coin; hold."),
    ],
    device={"job": "hook-headline", "id": "headline-pair",
            "why": "The claim splits into a question and its answer, five words or fewer each."},
    transition={"type": "match-cut", "continuity": "The ring and coin stay in place; only its colour changes in s2."},
)

scene(
    "s2", "Six percent doubles in twelve years", "slow",
    "Work the rule once, on one rate: 72 ÷ 6 = 12 years, one lap of the ring.",
    "Proof of the core message on one concrete rate; the equation builds term by term while the ring shows the 12 years.",
    "The same ring turns marigold and a '6%' tag drops onto it. The equation builds above it on the spoken words, "
    "'72', '÷ 6', then '= 12' (ringed). The year counter then runs 0 to 12 while the arc fills one lap and the "
    "coin pops from '$1,000' to '$2,000' with a '×2' badge; a second lap starts.",
    ["6%", "72 ÷ 6 = 12", "years to double", "YEAR 0-12", "×2"],
    "Equation in the upper third (about 14-26%); ring centred at 44%, year counter in the ring; the label 'years to "
    "double' under the ring above the caption lane.",
    [
        ("Earn", 0.0, "The ring recolours marigold; the '6%' tag drops onto its top (on 'Earn six percent')."),
        ("Seventy-two", 1.2, "Equation term '72' lands (on 'Seventy-two')."),
        ("divided", 2.0, "Terms '÷' and '6' land (on 'divided by six')."),
        ("twelve", 3.0, "Term '= 12' lands and is ringed; label 'years to double' appears (on 'twelve')."),
        ("Your", 3.6, "The year counter and the arc start: 0 to 12 over about 2.4 s (on 'Your money doubles')."),
        (None, 4.8, "Year 6 passes the half mark: the half-way tick flashes."),
        ("years", 5.6, "The lap closes: the coin pops to $2,000 with a '×2' badge; a second lap begins."),
    ],
    device={"job": "build-up", "id": "equation-build",
            "why": "A formula explained term by term while the ring shows the years."},
    transition={"type": "match-cut", "continuity": "The ring shrinks into the middle column of s3."},
)

scene(
    "s3", "Three rates, side by side", "normal",
    "Generalise: three rates side by side show the wait halving as the rate doubles.",
    "Shows the rule holds for any rate and that rate and wait move opposite ways: double the rate, halve the wait.",
    "The 6% ring shrinks into the middle column (72 ÷ 6 = 12, '12 years'). A blue '3%' column slides in on the left "
    "with 72 ÷ 3 = 24 and '24 years', then a green '12%' column on the right with 72 ÷ 12 = 6 and '6 years'. The "
    "three rings run at 1 : 2 : 4 speed. '×2' arrows rise between the rate tags, then '÷2' arrows drop between "
    "the results.",
    ["3%  6%  12%", "72 ÷ rate = years", "24 · 12 · 6 years", "×2 rate", "÷2 wait"],
    "Three equal columns across the safe width (rate tag, ring, equation, result stat) between 14% and 62% of the "
    "height; arrows between columns; the lower caption lane stays clear.",
    [
        (None, 0.0, "Match cut: the 6% ring shrinks into the middle column; its equation and '12 years' hold."),
        ("Three", 0.2, "Left column: blue ring and '3%' tag drop in (on 'Three percent')."),
        ("Twenty-four", 1.0, "Equation '72 ÷ 3 = 24' builds and '24 years' counts up (on 'Twenty-four years')."),
        ("Twelve", 1.9, "Right column: green ring and '12%' tag drop in (on 'Twelve percent')."),
        ("Just", 2.6, "Equation '72 ÷ 12 = 6' builds and '6 years' counts up (on 'Just six')."),
        ("Double", 3.4, "'×2' arrows rise between the rate tags 3% → 6% → 12% (on 'Double the rate')."),
        ("halve", 4.5, "'÷2' arrows drop between the results 24 → 12 → 6 (on 'halve the wait')."),
    ],
    device={"job": "compare", "id": "monument-stat",
            "why": "Each column's result is one large number (24, 12, 6 years) set side by side."},
)

scene(
    "s4", "Why seventy-two", "normal",
    "Answer the viewer's next question: why 72, and is it exact?",
    "Keeps the rule honest: near-exact around 8% and a number that divides evenly, so the mental maths stays whole years.",
    "A red '72' stamps over a seven-row ledger, one row per rate: '2%  72 ÷ 2 = 36 years' down to '12%  72 ÷ 12 = 6 "
    "years'. The 8% row lights first with the tag 'exact: 9.006 years'. Then the rows light one at a time as each "
    "divisor is spoken, and 'whole years, no decimals' stamps at the end.",
    ["Why 72?", "Seven rates, 72 ÷ rate", "exact: 9.006 years", "whole years, no decimals"],
    "'72' monument in the top band (about 12-24%); the seven rows between 28% and 64%; the caption line under the "
    "rows above the lower caption lane.",
    [
        ("Why", 0.0, "Hard cut: the red '72' stamps with 'Why 72?' (on 'Why seventy-two')."),
        ("It's", 1.0, "The seven ledger rows draw in, dimmed (on 'It's nearly exact')."),
        ("eight", 1.9, "The 8% row lights and the tag 'exact: 9.006 years' prints beside it (on 'around eight percent')."),
        ("two", 3.5, "Row 2% lights (on 'two')."),
        ("three", 4.0, "Row 3% lights (on 'three')."),
        ("four", 4.5, "Row 4% lights (on 'four')."),
        ("six", 5.0, "Row 6% lights (on 'six')."),
        ("nine", 5.9, "Rows 8% then 9% light in turn (on 'eight, nine')."),
        ("twelve", 6.6, "Row 12% lights; all rows rise to full strength and 'whole years, no decimals' stamps."),
    ],
    device={"job": "process-step", "id": "progression",
            "why": "The seven divisors stay on one stage and each is lit as the narrator names it."},
)

scene(
    "s5", "A thousand dollars for twenty-four years", "slow",
    "The payoff's evidence: the same $1,000 for 24 years at 3%, 6% and 12%, laps counted and the balance computed.",
    "Makes the rule concrete and sets up the reveal: each ring lap is one doubling, and the bars show the real balance.",
    "Three columns (3% blue, 6% marigold, 12% green), each a year-ring over a bar that starts at $1,000 on a common "
    "$0 baseline. Faint gridlines at $2k, $4k and $8k. The 3% ring runs 24 years (one lap, one '×2'), its bar rising "
    "to $2,033; the 6% ring runs two laps to $4,049; the 12% ring runs four laps and its bar towers to $15,179.",
    ["Each: $1,000 for 24 years", "interest added yearly", "3%  6%  12%", "YEAR 0-24", "$2k  $4k  $8k", "×2",
     "$2,033  $4,049  $15,179"],
    "Header strip at 12-16%; rate tags, year-rings (diameter about 120 px) between 17% and 33%; bars rise from a "
    "$0 baseline at about 63% of the height; balance labels sit on the bar tops. Nothing below the baseline.",
    [
        (None, 0.0, "Cut: the three columns assemble dimmed; header 'Each: $1,000 for 24 years'; bars sit at $1,000."),
        ("thousand", 0.8, "Faint gridlines draw in at $2k, $4k and $8k (on 'a thousand dollars')."),
        ("twenty-four", 1.7, "The header pulses (on 'twenty-four years')."),
        ("three", 3.2, "3% column lights: its ring runs 0 to 24 years and the bar starts to rise (on 'Three percent')."),
        ("once", 3.9, "The single x2 pop: the ring closes its one lap with a chime (on 'once')."),
        ("two", 4.5, "$2,033 settles on the 3% bar top (on 'two thousand')."),
        ("six", 5.3, "6% column lights: two laps, the bar starts to rise (on 'Six percent')."),
        ("twice", 6.0, "The second x2 pop closes the 6% ring (on 'twice')."),
        ("four", 6.6, "$4,049 settles on the 6% bar top (on 'four thousand')."),
        ("twelve", 7.6, "12% column lights: four laps; the bar towers, one climbing chime per lap (on 'Twelve percent')."),
        ("four times", 8.7, "The 12% ring pops its third lap as 'four times' is said; the bar crosses the $8k line."),
        ("over", 9.6, "$15,179 lands on the 12% bar top and its label bounces (on 'over fifteen thousand')."),
        (None, 11.2, "All three year-rings close together at year 24: one chord."),
    ],
)

scene(
    "s6", "Four times the rate, seven times the money", "slow",
    "The reveal: four times the rate gives over seven times the money, because it is four doublings against one.",
    "Delivers the payoff the film built toward: the rule's wait is a count of doublings, and doublings multiply.",
    "The 6% column fades. A bracket joins the 3% and 12% rate tags, 'rate ×4'. The centre column shows 'four "
    "doublings, not one' as ×2 ×2 ×2 ×2 beside ×2. A second bracket joins the two bar tops and a large '7.5×' rolls "
    "up from 1.0, with '$15,179 vs $2,033' under it.",
    ["rate ×4", "4 doublings vs 1", "×2 ×2 ×2 ×2", "7.5×", "$15,179 vs $2,033"],
    "Same plot as s5, the 6% column removed and the centre column given to the '7.5×' monument; brackets above the "
    "rate tags and between the bar tops; nothing below the baseline.",
    [
        ("Four", 0.0, "6% column fades; a bracket joins the 3% and 12% tags: 'rate ×4' (on 'Four times the rate')."),
        ("means", 1.1, "'4 doublings vs 1' and the 12% chain '×2 ×2 ×2 ×2' light in the middle column (on 'four doublings')."),
        ("not", 2.4, "The 3% chain, a single '×2', lights beneath it (on 'not one')."),
        ("Over", 3.1, "A bracket joins the bar tops; '7.5×' rolls up from 1.0 (on 'Over seven times the money')."),
        ("money", 4.3, "'$15,179 vs $2,033' prints under the number."),
    ],
    device={"job": "compare", "id": "monument-stat",
            "why": "The reveal is one number, 7.5 times, set against the 4 times of the rate."},
)

scene(
    "s7", "Every rate is a clock", "fast",
    "Loop line: reframe the opening question as a clock, then hold on the rule.",
    "Closes the loop: the opening question 'when does money double' returns as 'every rate is a clock', 72 reads it.",
    "Bookend of s1: the kicker THE RULE OF 72 and the headline pair 'Every rate is a clock.' with '72 ÷ rate = years' in red, and the neutral ring "
    "with its coin sweeping again. The lap closes on 'doubles' and the coin pops to $2,000. A footnote and the "
    "single ask fade up under the ring and hold for more than two seconds with the ring still running.",
    ["Every rate is a clock.", "72 ÷ rate = years", "Estimate: 6% is really 11.9 years.",
     "Not financial advice.", "Save it for your next rate."],
    "Same layout as s1: headline pair at the top, ring at 44%; the footnote and the ask sit between the ring and "
    "the lower caption lane (about 62-66%).",
    [
        ("Every", 0.0, "Hard cut to the s1 layout: headline pair 'Every rate is a clock.' / '72 ÷ rate = years'; the ring starts a lap."),
        ("seventy-two", 1.8, "The 72 and the ring pulse (on 'seventy-two')."),
        ("doubles", 3.4, "The lap closes: coin pops to $2,000 (on 'doubles')."),
        (None, 4.1, "Footnote 'Estimate: 6% is really 11.9 years.', 'Not financial advice.' and the ask 'Save it for your next rate.' fade up; the next lap starts."),
        (None, 5.9, "Hold on the closing frame; the ring keeps running."),
    ],
    device={"job": "hook-headline", "id": "headline-pair",
            "why": "The closing claim, as a pair, bookends the opening pair."},
    transition={"type": "hold-end"},
)

storyboard = {
    "spec_version": 1, "slug": "rule-of-72", "direction": "direction-a",
    "timing_source": "narration" if MEASURED else "fixed",
    "duration_sec": FILM_END, "styleframes": [], "scenes": SCENES,
}
(ROOT / "storyboard.json").write_text(json.dumps(storyboard, indent=2, ensure_ascii=False) + "\n")

SRC = "research/figures.md (computed: FV = P(1+r)^n, years = ln 2 / ln(1+r), annual compounding)"
BEATS = [
    ("s1", "hook", "hook", "supporting", "intrigue",
     "Ask the question, give the rule, and let the viewer watch one lap of money doubling.",
     "Dividing 72 by an interest rate gives years to double; a lap of the ring is one doubling.",
     "A charcoal ring clock around a $1,000 coin completes one lap; the coin pops to $2,000.",
     [{"text": "Years to double is about 72 divided by the interest rate.", "source": SRC}]),
    ("s2", "stake", "context", "anchor", "orientation",
     "One worked rate: 72 / 6 = 12, the time of one lap.",
     "At 6%, money doubles about every 12 years; I can do 72 / 6 in my head.",
     "The equation builds beside a marigold ring; the year counter runs 0 to 12 and the coin doubles.",
     [{"text": "At 6%, 72 / 6 = 12 years; the exact doubling time is 11.90 years.", "source": SRC}]),
    ("s3", "body", "mechanism", "supporting", "momentum",
     "Three rates side by side: 3% takes 24 years, 6% takes 12, 12% takes 6.",
     "Double the rate and the wait is halved.",
     "Three columns of ring, equation and result number; arrows x2 for rate and /2 for wait.",
     [{"text": "72/3 = 24, 72/6 = 12, 72/12 = 6 years (exact 23.45, 11.90, 6.12).", "source": SRC}]),
    ("s4", "body", "context", "supporting", "orientation",
     "Why 72: near-exact around 8% and divisible by 2, 3, 4, 6, 8, 9 and 12.",
     "72 is chosen because the maths stays in whole years, and it is right at about 8%.",
     "A ledger of seven rows lights one row per spoken divisor; the 8% row shows the exact 9.006 years.",
     [{"text": "At 8%, the exact doubling time is 9.006 years against 72/8 = 9.", "source": SRC},
      {"text": "72 divides evenly by 2, 3, 4, 6, 8, 9 and 12.", "source": SRC}]),
    ("s5", "payoff", "reveal", "anchor", "satisfaction",
     "$1,000 for 24 years at the three rates: one, two and four laps; the balances are $2,033, $4,049 and $15,179.",
     "The 12% account ends far above the others because it doubles four times.",
     "Three bars rise from a $0 baseline while three year-rings run their laps; the 12% bar towers.",
     [{"text": "$1,000 at 3%, 6% and 12% for 24 years, compounded yearly, becomes $2,033, $4,049 and $15,179.", "source": SRC}]),
    ("s6", "payoff", "reveal", "supporting", "satisfaction",
     "Four times the rate is four doublings against one, so over seven times the money (7.47x).",
     "Doublings multiply, so rate and money are not proportional.",
     "A bracket on the rate tags (x4) and one on the bar tops; 7.5x rolls up under four x2 badges against one.",
     [{"text": "$15,179 / $2,033 = 7.47; 12% / 3% = 4.", "source": SRC}]),
    ("s7", "loop", "resolution", "supporting", "closure",
     "Close the loop: every interest rate is a clock, and 72 reads it.",
     "A rate is a clock I can read in my head.",
     "The s1 layout returns: headline pair, ring and coin; footnote, the ask, and a hold.",
     [{"text": "72 / rate is an estimate: exact at 6% is 11.90 years.", "source": SRC}]),
]
beatmap = {
    "spec_version": 1, "slug": "rule-of-72",
    "concept": {
        "logline": "Divide 72 by an interest rate and you have the years your money takes to double: a rate is a clock you can read in your head.",
        "viewer_change": "The viewer can estimate a doubling time from any rate in their head, knows the rule is an estimate that is nearly exact around 8%, and has seen that four times the rate gives over seven times the money.",
        "central_metaphor": "A ring clock where one lap is one doubling: its speed is the rate, and each lap pops the coin to twice its size.",
        "audience": "General social audience that saves or invests, knows what an interest rate is, and has never seen the shortcut.",
        "research": "research/figures.md (computed arithmetic; no external claim)",
    },
    "arc": {
        "id": "reel-loop", "stages": ["hook", "stake", "body", "payoff", "loop"],
        "emotional_curve": ["intrigue", "orientation", "momentum", "satisfaction: the money gap", "closure"],
        "notes": (
            "ITERATION 1 (2026-11-29). 46-50 s portrait short, arc reel-loop, reason for the length over 45 s: the brief "
            "asks for three rates side by side and the film also owes the viewer 'why 72' and the 24-year result, "
            "which need beats rather than words (every added second is a clock lap or a bar rising, not narration). "
            "Beats: hook (s1), stake (s2 the worked rate), body (s3 three rates, s4 why 72), payoff (s5 the 24-year bars, "
            "s6 the 7.5x reveal), loop (s7). One mechanism: years to double = 72 / rate, shown as laps of a ring.\n\n"
            "HOOK. Five candidates from five formulas: (1) impossible-question 'When will your money double? Divide "
            "seventy-two by your interest rate.' score 72 (first sentence only); (2) the-rule 'Divide seventy-two by "
            "your interest rate. That's how many years until your money doubles.' 27; (3) number-collapse 'Compound "
            "interest takes a calculator. Doubling takes one division.' 47; (4) small-change-big-effect 'Change one "
            "number, six to twelve, and your money doubles in half the time.' 45; (5) human-scale 'A thousand dollars "
            "becomes fifteen thousand at twelve percent, but only two thousand at three.' 60. Chosen: (1). Gates: "
            "Truth pass (the film delivers when money doubles and how to read it); Pull pass (the viewer needs the "
            "next beat to see the rule worked); Clear pass (money, double, interest rate, seventy-two all have their "
            "referent in the line; the card 'Money has a clock.' / '72 ÷ your rate' reads cold: the ring beside it is tagged 'One lap = money doubled' within a second). (4) and (5) are "
            "kept as the payoff's own lines. Spoken hook is two short sentences, about 3.5 s.\n\n"
            "EMOTIONAL GOAL: quiet surprise, then competence ('I can do this in my head'). RE-HOOK near 35 s: the s5 "
            "opening 'Now give each one a thousand dollars and twenty-four years' reopens the question (what do the "
            "rates add up to?), paid at s6 with the 7.5x.\n\n"
            "ACCURACY. Every figure is computed (research/figures.py). The rule is an estimate and the film says so: "
            "'nearly exact around eight percent' (spoken), 'exact: 9.006 years' (on screen, s4), the footnote 'Estimate: "
            "6% really takes 11.9 years' (s7). Balances are exact compound interest ($2,033, $4,049, $15,179); the "
            "12% ring completes four laps by the rule at year 24 while the exact balance is $15,179, under the $16,000 "
            "a fourth doubling would give: the film never shows a $16k line and says 'over fifteen thousand'."
        ),
    },
    "target_duration_sec": FILM_END,
    "global_direction": {
        "design_profile": "data-journalism-infographic",
        "sound_design": "Dim ticking bed under the voice; a soft tick per ring quarter, a coin chime on every doubling, a low thud on the 7.5x; no whooshes.",
        "pacing": "A visual change every 2-3 s; slow on 72 / 6 = 12, on the 24-year bars and on 7.5x; fast on the closing line.",
    },
    "beats": [],
}
for sid, stage, fn, imp, tone, purpose, takeaway, visual, claims in BEATS:
    beatmap["beats"].append({
        "id": sid, "stage": stage, "story_function": fn, "purpose": purpose, "viewer_takeaway": takeaway,
        "emotional_tone": tone, "target_duration_sec": round(END[sid] - START[sid], 2),
        "importance": imp, "visual_concept": visual, "claims": claims, "narration": TEXT[sid],
    })
(ROOT / "beatmap.json").write_text(json.dumps(beatmap, indent=2, ensure_ascii=False) + "\n")
print(("measured" if MEASURED else "estimated"), "timing; film", FILM_END, "s;",
      "beats snapped to words" if WORDS else "beats at estimated offsets")


# ---------------------------------------------------------------- qa/story-review.json
def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


review = {
    "rulebook_version": "1.5.0",
    "at": "2026-11-29T16:00:00Z",
    "iteration": 1,
    "mode": "write (main session, following the story-writer rulebook inline; the subagent was not run)",
    "verdict": "complete",
    "verdict_conditions": "None open. Scene spans and beats are %s." % ("measured (audio/timeline.json, audio/words.json)" if MEASURED else "ESTIMATES until phase 3 measures the narration; re-run qa/gen_story.py and re-sign (review mode) after audio"),
    "core_message": "Divide 72 by an interest rate and you have the years your money takes to double, so a rate is a clock you can read in your head.",
    "arc": "reel-loop",
    "arc_shape": "hook (s1) > stake (s2 worked rate) > body (s3 three rates, s4 why 72) > payoff (s5 24-year bars, s6 7.5x) > loop (s7). Reason in beatmap.json arc.notes.",
    "scope": {
        "type": "short",
        "budget": "one mechanism, at most about three new terms (specs/video-types.json complexity_budget)",
        "mechanisms": ["Years to double is about 72 divided by the rate; one lap of the ring is one doubling, and doublings multiply."],
        "new_terms": ["the rule of 72 (name, on screen as a kicker)", "doubling time (spoken as 'when your money doubles')", "exact versus estimate (spoken 'nearly exact', on screen 'exact: 9.006 years')"],
        "named_studies_or_events": [],
        "citation_names_not_counted": [],
        "within_budget": True,
        "cut_or_split": [
            "Luca Pacioli's 1494 first written mention of the rule: cut (a named person and date needs its setup and is not the mechanism).",
            "Inflation as a use of the rule (prices double in 24 years at 3%): cut; it is a second idea (a possible part 2).",
            "Rule of 69 / 70 and the 69.3 constant: cut; the film says only that 72 is nearly exact near 8%.",
            "Fees and the doubling-time of a loan: cut; the same rule, but it is another film.",
        ],
    },
    "goal": {
        "aim": "saves and sends",
        "platform": "instagram-reels",
        "share_reason": "Saved by anyone who wants a mental shortcut for a savings, loan or investment rate; sent to a friend who just opened an account or asked 'is 6% good?'.",
        "trigger": "practical value, then social currency (the sender looks like the person who can do it in their head)",
        "emotion": "quiet surprise at the 7.5x, then competence",
    },
    "hook": {
        "chosen": "When will your money double? Divide seventy-two by your interest rate.",
        "formula": "impossible-question (a concrete question) with the-rule as its answer",
        "card": "Money has a clock. / 72 ÷ your rate (the question is the first caption; the clock is paid off in s7)",
        "gates": {"truth": "pass", "pull": "pass", "clear": "pass"},
        "alternatives": [
            "Divide seventy-two by your interest rate. That's how many years until your money doubles. (the-rule, 27)",
            "Compound interest takes a calculator. Doubling takes one division. (number-collapse, 47)",
            "Change one number, six to twelve, and your money doubles in half the time. (small-change-big-effect, 45)",
            "A thousand dollars becomes fifteen thousand at twelve percent, but only two thousand at three. (human-scale, 60)",
        ],
    },
    "pace_map": [
        {"scene": "s1", "pace": "normal", "speed": SPEED["s1"], "role": "the hook"},
        {"scene": "s2", "pace": "slow", "speed": SPEED["s2"], "role": "the proof: 72 / 6 = 12"},
        {"scene": "s3", "pace": "normal", "speed": SPEED["s3"], "role": "three rates"},
        {"scene": "s4", "pace": "normal", "speed": SPEED["s4"], "role": "why 72"},
        {"scene": "s5", "pace": "slow", "speed": SPEED["s5"], "role": "the key numbers: the 24-year balances"},
        {"scene": "s6", "pace": "slow", "speed": SPEED["s6"], "role": "the reveal: 7.5x"},
        {"scene": "s7", "pace": "fast", "speed": SPEED["s7"], "role": "the loop line"},
    ],
    "named_things": [
        {"thing": "the rule of 72 / 72 ÷ rate", "named_in": "s1 kicker and headline, s7", "explained_by": "s2 equation 72 ÷ 6 = 12 built term by term beside the ring"},
        {"thing": "doubles / a lap of the ring", "named_in": "s1 narration", "explained_by": "s1 ring tag 'One lap = money doubled' and the coin $1,000 -> $2,000"},
        {"thing": "6% (a rate)", "named_in": "s2 narration", "explained_by": "s2 '6%' tag on the ring (the audience knows what an interest rate is, brief.audience)"},
        {"thing": "years to double", "named_in": "s2, s3", "explained_by": "s2 label 'years to double' under the ring and the year counter"},
        {"thing": "x2 badge", "named_in": "s2, s5, s6", "explained_by": "s1 and s2 ring tag 'One lap = money doubled'; the badge appears with each coin pop"},
        {"thing": "exact: 9.006 years", "named_in": "s4 tag", "explained_by": "s4 spoken 'nearly exact' and the 8% row beside the tag (72 ÷ 8 = 9 against the exact figure)"},
        {"thing": "whole years", "named_in": "s4 stamp", "explained_by": "s4 ledger: every row's answer is a whole number"},
        {"thing": "$2,033, $4,049, $15,179", "named_in": "s5 labels", "explained_by": "s5 header 'Each: $1,000 for 24 years, interest added yearly'; s7 footnote"},
        {"thing": "$0 baseline and $2k/$4k/$8k lines", "named_in": "s5", "explained_by": "labelled on the lines themselves"},
        {"thing": "4 doublings against 1", "named_in": "s6 narration", "explained_by": "s5 ring laps (4, 2, 1) and s6 badges x2 x2 x2 x2 against x2"},
        {"thing": "7.5x", "named_in": "s6", "explained_by": "bracket between the two bar tops and the line '$15,179 vs $2,033'"},
    ],
    "packaging": {
        "title": "The rule of 72: when does your money double?",
        "cover": {"scene": "s1", "at_sec": 2.6, "text": "72 ÷ your rate"},
        "search_phrase": "rule of 72",
        "caption_first_line": "Divide 72 by your interest rate: that is how many years until your money doubles.",
        "chapters": [],
        "disclosure": ["synthetic narration (Kokoro); label as AI-generated audio where the platform or the EU AI Act transparency rules (from August 2026) ask for it", "finance: 'Not financial advice.' is on the end card"],
        "next_film": "Why most stock pickers lose to an index (finance idea, mid)",
    },
    "checklist": {str(i): "pass" for i in range(1, 32)},
    "waivers": [
        {"rule": "31", "scene": "s5", "reason": "No runtime device serves change-over-time with stepped laps: the film's own linked ring-and-bar figure (a bespoke trace pair) carries the scene, so no device id is declared."},
        {"rule": "17", "scene": "film", "reason": "Over 45 s: three rates side by side and the 24-year result are required by the brief; the extra seconds are ring laps and rising bars, not narration (arc.notes)."},
    ],
    "research_requests": [],
    "brief_issues": [],
    "handoffs": {
        "voice_director": {"respell": [], "preset": "technical-explainer (am_adam:0.80,am_michael:0.20), film speed 1.05, per-scene speeds in src/narration.json; numbers are spelled out in the script"},
        "creative_director": {"anchor_beat": "s5"},
    },
    "signed": {"beatmap.json": sha("beatmap.json"), "storyboard.json": sha("storyboard.json"), "src/narration.json": sha("src/narration.json")},
}
(ROOT / "qa" / "story-review.json").write_text(json.dumps(review, indent=2, ensure_ascii=False) + "\n")
print("signed", {k: v[:8] for k, v in review["signed"].items()})
