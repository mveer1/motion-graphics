# Production report: How Your Muscles Actually Grow (Sinew demo)

- **Form:** mid, landscape 1280x720 at 30 fps, 97.5 s (91.4 s measured narration + sting). Pillar: performance (muscle growth).
- **Delivered:** `out/how-muscles-grow-landscape.mp4` (v3), poster `poster.jpg`. Earlier renders: `renders/history/landscape/`.
- **Gates:** streams OK, -17.1 LUFS integrated (target -16 +-2), true peak -1.5 dBTP, zero black frames, 97.50 s.
- **Reviews:** `qa/creative-review.json` min 4, mean 4.17 (pass); `qa/fitness-review.json` mean 7.9, critical dimensions 8/8/8, pass after v2/v3 fixes.

## Built from the kit (nothing one-off)

| System | Used for |
|---|---|
| `studio-rig.js` + `tibi.js` | Tibi side view, 27 curl reps, 23 expression changes, 19 blinks, x-ray muscle mode, biceps highlight and pulse |
| `exercises.js` | `biceps-curl` exercise (end-on dumbbells), a follower for the load arrow |
| `anatomy.js` | muscle, fascicle, fibre, myofibril, sarcomere (contract/relax), zoom ladder, fibre cross-section growth |
| `graphics.js` | gym and plate environments, title card, callouts, myth stamp, lower thirds, evidence badges (4 grades), source chips, signal flow, time-series chart, end card, sting |
| `sinew_sound.py` | brand bed (home/lift/turn/lift/home), 63 SFX events, spark chime on the logo |
| Shared pipeline | studio.py new/validate/captions/build, Kokoro (am_michael 1.05; slow scenes 0.94), Whisper word captions (phrase grouping), HyperFrames render, QA gates, poster |

## Timeline of the build (2026-11-08)

TTS 6 scenes (about 2 min under the host lock) -> captions (Whisper, 2 runs) -> composition -> 3 snapshot passes (found the missing gym layer, panel overflow, chart label drift) -> render v1 (2 m 31 s) -> review found 2 critical science issues -> v2 (2 m 24 s) -> review found 3 minor layout issues -> v3 (2 m 23 s) -> reviews pass.

## Lessons (for the rules)

1. A chart's line may only pass through measured points; an "it settles" endpoint is fabrication. Rule added to the quality rubric (section 4) and research protocol.
2. Check which paper a number comes from: an abstract that cites earlier work is not the source of those numbers.
3. A layer visible at frame 0 that fades in again later needs `immediateRender:false` (already a known pitfall; now in visual-systems.md).
4. The determinism lint bans `.play(`: kit method names avoid it (`sting.start`).

## Open

- Listen on a phone and speakers (F10); stereo mux decision (workspace TODO).
- Publishing metadata (title, sources in the description, AI-voice disclosure) per the story-review packaging.
- Story sign-off was written by the main session applying the story-writer rulebook; run the subagent's `review` for its own verdict.
