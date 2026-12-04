# Calf Training Ranked: production report (2026-12-01)

Mid-form, landscape 1280x720, 118.1 s, voice am_michael 1.05, runtime 1.19.0, style sinew-lab / body-lab v3.

**Built:** one 3D gym corridor, six stations 1200 units apart; the camera is the transition (crane pull-back reveal, dive, dolly-out/pan/dolly-in glides, a 4-station whip with speed streaks, push-ins on the heel). Standing and seated raises use kit rigs (`calfraise`, `seatedcalf`); single-leg step raise (heel drops below the step), donkey raise, skipping (rope tube driven by time) and incline walking are built in `src/index.html` from the same pose keys. Candidates to promote into `src/studio/` (then `kit-release`).

**Evidence:** Kinoshita 2023 and OpenStax (carried over), Larsen 2025 and Goli 2026 (abstracts read via Europe PMC 2026-12-01). Stars are labelled Sinew's judgement; donkey, jumps, walking and single-leg are labelled "rated on mechanics, no trial". Searches for foot-position and plyometric-size trials found nothing usable, so no such claim is made.

**Checks run:** `studio.py validate` pass; `fitness.py dossier`/`check` 0 errors; snapshots reviewed by eye at ~40 moments; final render: 5 QA gates pass (-17.1 LUFS), `fitness-qa.py` frozen=0 (first render had two frozen stretches: fixed and re-rendered).

**Not done / open:** nobody has listened or watched in full; `qa/creative-review.json` and `qa/fitness-review.json` not scored; G1/G3 human sign-off pending (never self-signed). Story sign-off was made inline in the main session, not by the story-writer subagent. Direction QA warnings (subject placement right in 9 scenes, character in 11 of 11, `pan` 60% of exits) are by design of the corridor layout. Rig numeric QA (`rig3d-check`) was not run on the four project-local rigs. Jump height and gait are illustrative and unmeasured. s5/s11 are one word over the word budget (waived).
