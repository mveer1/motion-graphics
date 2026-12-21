# Production report: lifting-faster-runner (first long-form Sinew film)

Date: 2026-11-28. Film: `renders/landscape/final.mp4` (also `out/lifting-faster-runner-landscape.mp4`), 1280x720, 30 fps, 361.6 s (6:02), five chapters, 28 scenes. Idea source: `docs/project-ideas.md` (fitness), research note `docs/fitness-ideas-research.md`.

## What was built, in order

| Phase | Result |
| --- | --- |
| Research | `research/dossier.json`: 10 sources verified against Europe PMC abstracts (full texts not read), 12 claims graded; one mechanism source added mid-build (Albracht 2013, preliminary). `fitness.py dossier` 0 errors. |
| Story | Inline draft, then an independent story-writer review: verdict `complete`, hashes recorded. It tightened the narration (s1, s6, s10-s13, s15, s16, s18, s21) and added on-screen glosses. One non-blocking research request (four glosses) carried to G1. |
| Audio | Kokoro `am_michael` 1.05x, 361.6 s; Whisper recognised every narrated word; captions 99 sentence cues (8 split at commas by hand). |
| Visuals | 2D Cobalt Sculpt Tibi (jog, back squat), brand graphics, SVG stand-ins for the storyboard's devices (the runtime DOM devices are unrendered on this host). Authored per chapter (`ch1.js` to `ch5.js`, `lib.js`). |
| Sound | `audio/generate_bed_and_sfx.py`: Sinew bed and 108 sound effects placed on measured words. |
| Build | `studio.py build`: segmented render 8.4 min at about 290 MB peak; five technical gates pass; loudness -17.0 LUFS (target -16 +/-2). |

## QA

- Technical gates: pass. `fitness-qa.py`: pass on the second build (frozen=0, motion=0.99). The first build failed: the s28 end card sat static for 5.5 s under narration; fixed with a slow push-in and a staggered sources reveal.
- `motion-qa.py`: 0 objective failures, 34 measured warnings: low occupancy in all 28 scenes, the same layout in 27 of 28, crossfade at 23 of 27 boundaries, uniform entrance durations.
- Creative review: mean 3.42, FAIL (pass line 3.5; no criterion below 3). Fitness review: mean 6.8 of 10, FAIL (information density 5; anatomical 7 and biomechanical 6 are below the critical 8). Scores are from frames, QA output and a dossier-to-screen number cross-check; nobody has watched or listened to the film.
- Gates: G1 awaiting a human, G2 pending (`fitness-animatic.py` not run), G3 fail (rubric), G4 pass.

## Deviations and honest limits

- Playwright is not installed here, so `frame-review.py` could not run; layout was checked from three `hyperframes snapshot` passes (about 25 overlaps and clips fixed).
- Devices declared in the storyboard are drawn as SVG equivalents; `studio.py validate` shows device warnings for this reason.
- Four word-budget notes (s4, s5, s7, s26) are waived because the narration was signed before it was measured.
- The planned empty-stage dip between chapters was not built; chapters cross-fade.
- The half-squat trial is shown as a back squat, tagged illustrative in s13 only.
- First long-form data points: a 6-minute landscape film renders in segments in 8.4 minutes at about 290 MB on the M2; the full composition needs about 495 stride cycles of runner A plus a scrolling track, and builds without trouble.

## Fix list for the next iteration (priority order)

1. Readability: lift text to the 18.7 px floor, fill the panel, vary the frame between chapters (layout and hero object). Per the workspace rule, fold the layout variety into the `body-lab` template rather than patching this film only.
2. Tie the force-arrow pulse to the gait's contact phase; keep the "back squat" tag on screen through s13.
3. Build the chapter empty-stage dip.
4. Human: watch and listen; confirm the four glosses; G1 and G3 sign-off in `qa/fitness-signoff.json`.
5. Packaging: working title "Does lifting make runners faster? What the research shows"; cover frame s27 at 342.25 s (exported to `out/lifting-faster-runner-landscape-cover.png`), cover text "LIFT -> RUN" to be added; next film: the short built on the heavy-lifting finding.
