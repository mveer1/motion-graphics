# Owner review — Barbell / E-Z Bar Curl (`barbell-ez-bar-curl`)

> Windows authoring pass, 2026-12-22 (`projects/windows-plan.md`, `CRAFT-PLAYBOOK.md`). Status: **waiting for you** (hook pick = HITL-2, approval = HITL-3). Nothing committed.
> Timings are **estimated** (provisional `src/cues.js` / `src/captions.js`); the 16 GB Mac re-times everything from the real voice.

## One idea
**Straight bar or E-Z bar is basically a tie for your biceps, so pick the one your wrists like. Then: elbows pinned, body still.**

## Pick a hook (HITL-2)

| # | Line | Opening picture | Notes |
|---|---|---|---|
| **1 (recommended)** | "Straight bar or E-Z bar? For your biceps, it's basically a tie." | Two Tibis curling in sync (straight bar left, E-Z right), tags snap on their words, equal biceps glow, **"Tie."** | Settles a real gym debate in ~3 s. |
| 2 | "Straight bar feel awkward on your wrists? Your biceps won't miss it." | Close look at the camber turning the hands in | Rewritten after the story review (the old line claimed what the bends are *for*). |
| 3 | "Watch his hips. They're doing the lifting." | Cold open on the swing rep, then the still, lighter rep | True and punchy; skips the bar question, so the film would need restructuring. |

## The script as it will be heard (about 42 s, 104 words)

| Scene | ~Time | Pace | Words (with pauses) |
|---|---|---|---|
| Hook | 0.0–4.7 | 1.05 | Straight bar or E-Z ("easy") bar? *(pause)* For your biceps, it's basically a **tie**. *(pause)* |
| Answer | 4.7–15.0 | 0.95 | One small study put sensors on the biceps. *(pause)* Both bars read almost the same. *(pause)* The bends turn your wrists in a little. *(pause)* Pick the one that feels better. |
| Setup | 15.0–21.5 | 1.05 | Either way, it trains the front of your upper arms. *(pause)* Stand tall, hands shoulder width, elbows by your sides. |
| The rep | 21.5–28.1 | 0.95 | Curl by bending only at the elbows. *(slow)* Keep them pinned. Then lower slowly, almost to straight arms. |
| Mistake → fix | 28.1–34.2 | 0.95 | Too heavy? Your hips swing it up. *(pause)* Drop the weight a little. Keep your body still. |
| Close | 34.2–41.9 | 1.10 | Elbows pinned. Body still. Lower slow. *(pause)* Straight or E-Z, your wrists decide. |

## What you'll see (contact sheet: `qa/frame-review/contact-portrait.png`)
- **Hook:** high front view diving to eye level on two Tibis mid-curl. The E-Z bar is built in the page: a cambered shaft, with the hands turned in a little. "Straight" and "E-Z" snap above the heads on their words, then **"Tie."**
- **Answer:**
  - electrode dots on both biceps on "sensors" (a measurement drawn as a measurement);
  - equal glow on "almost the same";
  - the camera rises so the camber reads, with a crimson arc at the E-Z grip on "turn your wrists in";
  - back to eye level for **"Your call."**
- **Setup:** the straight-bar Tibi leaves. Front ¾, full body: the front of the upper arms light up with a pin, then emerald shoulder-to-elbow lines on "elbows by your sides".
- **The rep:** ¾ side; a solid fist arc; an emerald ring where the elbow starts, with the elbow dot staying inside; **"Elbows pinned."**
- **Mistake → fix:** same framing. The torso leans back, the hips drive forward and the elbow leaves its ring (slate dashed drift), **"Hips swing it up."** On "Drop the weight" the plates visibly shrink, then a clean rep, **"Lighter. Still."**
- **Close:** the pair returns; three cues on their words; the tags return on "Straight or E-Z"; Sinew mark and the general-education line.

## Why it's safe to say (light accuracy check, `research/dossier.json`)

| Claim | Source | Grade |
|---|---|---|
| Straight vs E-Z: small difference in biceps signal; the choice is "a matter of subjective comfort" | Marcolin 2018, PeerJ (PMID 30013836), abstract read 2026-12-22 | Preliminary (one small acute study, n = 12) |
| The bends turn the hands in a little | Equipment geometry | Established |
| Front of the upper arms | Elbow flexors; exercises.json roles | Established |
| Elbows by your sides, lower slowly, keep the body still; lighten the bar if the hips swing | ACE Bicep Curl guidance (read 2026-12-22); exercises.json `torso-swing` | Preliminary (coaching guidance) |

"Basically a tie" means **muscle signal, not growth**; no growth trial compares the two bars, and s2 says "one small study… sensors". Removed from the first draft: "Lighter weight and a still torso builds far more arm" (unsupported).

## Self-review checklist (`CRAFT-PLAYBOOK.md` §6)

| # | Check | Result |
|---|---|---|
| 1 | Frame 0 live, large | ✅ (pair mid-curl; standing-lift framing) |
| 2 | Hook ≤ 12 words, 3 types | ✅ |
| 3 | Payoff by ~12 s | ✅ (~3 s) |
| 4 | One idea | ✅ |
| 5 | Words / jargon / numbers | ✅ 104 words, no numbers |
| 6 | Pauses + one slow cue | ✅ |
| 7 | Say-show | ✅ |
| 8 | One focal point | ✅ (the hook stacks title, tags and "Tie." in sequence, not all at once) |
| 9 | Hero size | ✅ under the new standing-lift rule (full body, about 50%); see the playbook §4.1 note |
| 10 | Muscles readable | ✅ |
| 11 | Mistake/fix same framing | ✅ (no fault rig exists; the swing is authored as pose offsets on the same rig) |
| 12 | Motion, no freezes | ✅ by eye; `motion-qa` browser probe unavailable on Windows (Mac) |
| 13 | Accuracy | ✅ (scoped wording) |
| 14 | Style lock | ⚠️ **two Tibis** in the hook and close; the series says "one 3D Tibi". Your call. |

`story-writer` review (read-only) said "needs-work"; its fixes are applied, and the items it left for you are below (`qa/story-review.json` → `story_writer_review`).

## Decisions for you
1. **Hook:** 1, 2 or 3 (recommendation: 1).
2. **Two Tibis** for the verdict pair, or one Tibi that swaps bars (fallback: a straight → E-Z swap on "E-Z")?
3. **Respelling:** "easy bar" (`[[E-Z|easy]]`) or letters "E Z"?
4. **On-screen title:** "Barbell Curl" (current) or "E-Z Bar Curl"?
5. **Hook caption lane:** `lower` or `mid`?

## Files changed
`brief.json`, `project.json`, `fitness.json`, `research.json`, `research.md`, `research/dossier.json`, `beatmap.json`, `storyboard.json`, `qa/story-review.json`, `src/narration.json`, `src/index.html`, `src/cues.js` (provisional), `src/captions.js` (new, provisional), `audio/generate_bed_and_sfx.py` (reads the `w.*` anchors), `qa/frame-review/`, this file.
