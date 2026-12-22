# Owner review — Leg Press (`leg-press`)

> Windows authoring pass, 2026-12-22 (`projects/windows-plan.md`, `CRAFT-PLAYBOOK.md`). Status: **waiting for you** (hook pick = HITL-2, approval = HITL-3). Nothing committed.
> Timings are **estimated** (provisional `src/cues.js` / `src/captions.js`); the 16 GB Mac re-times everything from the real voice.

## One idea
**You don't need to sink the leg press all the way down. Stop before your hips lift.**

## Pick a hook (HITL-2)

| # | Line | Opening picture | Notes |
|---|---|---|---|
| **1 (recommended)** | "No need to sink the leg press all the way down." | Frame 0: sled already sinking toward you (behind-the-head view); knees reach the chest on "all the way" | Myth flip, answered at ~11 s by the 8-week study. Built for this one. |
| 2 | "Feel the leg press in your lower back? Watch your hips at the bottom." | Side view: hips lift off the pad | 13 words (cap 12); implies a cause we don't measure; pays off late. Would need re-ordering. |
| 3 | "See his hips curl off the pad? That rep went too deep." | Cold open on the fault, then the clean stop | True and visual; would need the study beat moved or cut. |

## The script as it will be heard (about 41 s, 107 words)

| Scene | ~Time | Pace | Words (with pauses) |
|---|---|---|---|
| Hook | 0.0–3.4 | 1.05 | No need to sink the leg press all the way down. *(pause)* |
| Answer | 3.4–12.2 | 0.95 | In one eight-week study, one leg stopped around a right angle. The other went all the way down. *(pause)* Both thighs grew about the **same**. |
| Setup | 12.2–18.4 | 1.05 | It works the front of your thighs and your glutes. *(pause)* Feet mid-platform, hips and back flat on the pad. |
| The rep | 18.4–25.3 | 0.95 | Lower slowly, knees in line with your toes. *(slow)* Stop before your hips lift. Press through your whole foot. |
| Mistake → fix | 25.3–31.8 | 0.95 | Too deep, and your hips lift off the pad. *(pause)* Your lower back rounds. *(pause)* That's your stop line. |
| Close | 31.8–40.7 | 1.10 | Hips down. Knees track your toes. Push through your whole foot. *(pause)* You don't need the last few inches. |

## What you'll see (contact sheet: `qa/frame-review/contact-portrait.png`)
- **Hook:** high dive into the over-the-head view; a hairline depth track with a crimson dot rides the sled path; knees reach the chest on "all the way".
- **Answer:** the open side; a knee-angle arc; a rep to the stop on "right angle", a deep rep on "all the way down", then **"About the same."**.
- **Setup:** behind the head, the front of both thighs light up with a pin; orbit to the open side for "glutes" (hidden from behind); an emerald heel-to-ball line on the platform, then an emerald hips-and-back line on the pad.
- **The rep:** true side; slow lowering; an emerald stop tick on the track and **"Hips stay down."**; the foot line returns on "whole foot".
- **Mistake → fix:** same framing, a step closer. The real fault rig rolls the pelvis: the pad line turns slate dashed, a roll arc grows with the measured roll, **"Hips lift."**. Then back to the stop: **"That's the stop."**, "Stop line" on the track.
- **Close:** wide rear ¾ with a continuous orbit; three cues on their words; the dashed "last few inches" fade off the track; Sinew mark and the general-education line.

## Why it's safe to say (light accuracy check, `research/dossier.json`)

| Claim | Source | Grade |
|---|---|---|
| ~100° vs full depth grew the front of the thighs about the same (8 weeks, 23 trained lifters, one leg each) | Larsen 2025, J Sports Sci (PMID 40113586), abstract read 2026-12-22 | Preliminary (one study) |
| Works the front of the thighs and the glutes | Martín-Fuentes 2020 systematic review; Da Silva 2008 | Moderate (acute EMG) |
| Setup cues; hips lifting / lower back rounding = gone too deep | ACE Seated Leg Press guidance (read 2026-12-22); rig `leg-press-deep` | Preliminary (coaching guidance) |

Removed from the first draft: "strong back support", the foot-position emphasis claim, and the unsourced "knee snap" cue.

## Self-review checklist (`CRAFT-PLAYBOOK.md` §6)

| # | Check | Result |
|---|---|---|
| 1 | Frame 0 live, large | ✅ |
| 2 | Hook ≤ 12 words, 3 types | ✅ (hook 2 is 13 words, flagged) |
| 3 | Payoff by ~12 s | ✅ (~11 s) |
| 4 | One idea | ✅ |
| 5 | Words / jargon / numbers | ✅ 107 words, no jargon, one number ("eight-week") |
| 6 | Pauses + one slow cue | ✅ |
| 7 | Say-show | ✅ except "knees in line with your toes" (pose only, no graphic) |
| 8 | One focal point | ✅ |
| 9 | Hero size | ✅ rear and side views; the close is wider (~45%) for the cue list |
| 10 | Muscles readable | ✅ |
| 11 | Mistake/fix same framing, fault rig | ✅ |
| 12 | Motion, no freezes | ✅ by eye; `motion-qa` browser probe unavailable on Windows (Mac) |
| 13 | Accuracy | ✅ (c3/c4 are coaching guidance, flagged for G1) |
| 14 | Style lock | ✅ |

`story-writer` review (read-only) said "needs-work, small fixes"; its fixes are applied (see `qa/story-review.json` → `story_writer_review`).

## Decisions for you
1. **Hook:** 1, 2 or 3 (recommendation: 1).
2. **Hook caption lane:** `lower` (gold standard) or `mid` (SERIES-INSTRUCTIONS §2D)?
3. **G1 later:** accept c3/c4 resting on coaching guidance (ACE) rather than trials?

## Files changed
`brief.json`, `project.json`, `fitness.json`, `research.json`, `research.md`, `research/dossier.json`, `beatmap.json`, `storyboard.json`, `qa/story-review.json`, `src/narration.json`, `src/index.html`, `src/cues.js` (provisional), `src/captions.js` (new, provisional), `audio/generate_bed_and_sfx.py` (reads the `w.*` anchors), `qa/frame-review/`, this file.
