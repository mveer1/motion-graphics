# Production report: The Complete Upper-Body Workout (2026-11-09)

Portrait 720x1280, 30 fps, 316.2 s, light theme. Delivered: `out/upper-body-workout-portrait.mp4`.

## What was built
- 12 exercises (push-up, dumbbell bench press, dumbbell fly, pull-up, one-arm row, rear-delt fly, seated press, lateral raise, prone Y-raise, incline curl, overhead triceps extension, dip) in four chapters, a posture beat, four growth rules and a close. Each exercise: number, name, muscles, 2-3 cues, a tip with its evidence grade and source, easier and harder swaps.
- Tibi (Cobalt Sculpt) in male and female, five camera views (side, front, back, top, above); muscle activation by role on Tibi's own body; flat-plane equipment built from Tibi's joints.
- Research (sonnet agent, Europe PMC verified): 26 claims, 23 sources. Story (story-writer agent, review mode): 35 scenes, ~707 words, signed off.

## Kit used (reusable)
`studio-rig.js` (new: per-joint foreshortening `pose.f`, `derive` hook), `sculpt.js` + generated `sculpt-data.js`, `exercises.js` (12 exercises + equipment), `graphics.js` (logo, badges), `brand.js`. New this round: back-view squat/running, views from above, finger joints, grip hands, bending shoe, curved straps, back-muscle detail.
Film-specific: `src/index.html` (one file, exercise table + builders), `build_cues.py` -> `src/cues.js` (word-snapped cues).

## Timings (M2, 8 GB)
Narration 67 s (Kokoro, one pass); captions 44 s (Whisper small.en); render 1,500 s per full build (4 segments), peak RSS about 810 MB; mux 8 s; QA 16 s. The film was rendered three times (two readability re-renders).

## QA
Gates: 720x1280, 30 fps, 316.2 s; -17.0 LUFS (target -16 +/-2), LRA 3.5 LU, true peak -1.4 dBTP; no black frames; Earshot spectral check passed.
Creative review: pass, mean 4.0 (lowest: composition 3). Fitness rubric: pass, mean 7.9 (scientific 9, anatomical 8, biomechanical 8, audio 7, information density 7). See `creative-review.json`, `fitness-review.json`.

## Open
1. A human has not listened to the audio (i1): Y-raise, rear-delt, lats pronunciations are judged by recogniser match only.
2. Four-word caption phrases can wrap to two lines and touch the floor line (i2): cap at three words if it bothers.
3. No domain-expert review of anatomy/biomechanics; poses are conceptual and labelled illustrative.
4. Trademark search for "Sinew" and "Tibi" before any publish; no music bed was added (narration only).

## Lessons for the template and style
- The per-exercise card pattern and the portrait bands (header to y 440, stage 440-850, captions below) worked; put them in the `fitness-explainer` template as a portrait variant.
- Minimum sizes: sources 17 px, legend 14 px, chips 18 px on a 720 px frame. Two re-renders were spent on this; make it a template rule and a `frame-review` check.
- Word-snapped cues (`at(scene, word)`) should become a runtime helper, with a build error when a word is not spoken (it caught three script/storyboard mismatches).
- Reps cost tweens: 12 figures at 6 samples per second was fine; 10 per second was not needed.
- Equipment must be inserted before Tibi (draw order); a station-per-exercise pattern with cross-fades kept each figure's rig cursor independent.
- Caption lane `mid` (hook) overlaps the stage; set `caption_lane: lower` on s1.
- Long-form portrait works with the segment renderer (4 segments, resumable); the form spec now allows it.
