# Chest Training Guide Full Production & Critique-Fix Rebuild

- **Date:** 2026-12-11
- **Branch / Commits:** `main (head 86aef85)`
- **Host / Environment:** `apple-silicon-8gb (macOS M2 8GB, Python 3.12, Kokoro 0.9.4 fallback, HyperFrames)`
- **Status:** `partial`

## Topics Covered

- TODO: Describe topics covered, decisions made, and key files modified.
1. **End-to-End 3D Sinew Fitness Production (`chest-training-guide`, `automate=True`):**
   - Built mid-form YouTube landscape explainer (`1280x720 @ 30 fps`, `166.90 s`, `"How Chest Workouts Actually Work"`) under `projects/fitness/chest-training-guide/` using the 3D kit (`tibi3d`, `anatomy3d`, `exercises3d`, and `src/chest-rigs.js`) with zero `% MVIC` or muscle-isolation claims and explicit `"illustrative"` and `"Not medical advice"` framing.
   - Synthesized `163.90 s` narration (`am_michael`, global speed `1.05`, scene speeds `0.92–1.10`) via local Kokoro `0.9.4` fallback (`fallback_used: true` — VoiceStudio unreachable at `127.0.0.1:3900`), paired with `157` word-timed captions (`src/captions.js`), `bgm.wav` (`Pinecone ambient`, CC0 1.0, `-42.1 LUFS` stem), and restrained tactile `sfx-track.wav` (`-37.0 LUFS` stem).
2. **Pre-Rebuild Multi-Critic Audit & Targeted Visual Fixes (`src/chest-rigs.js`, `src/index.html`):**
   - Initial critic cycle (`narration-critic` `845e63e5`: `67.6/100`; pre-fix `video-critic` `b1f4d79e`: `64.0/100`, `V-001`–`V-012`) uncovered transition seam overlaps, `s9` rear-angle back-mounted `Chest sEMG` sensor, `s4` ponytail bench clipping, `s5` divider/`8-WK RCT` overlap and right-edge clip, `s7` missing sustained `r_perp` lever arm, `s8` subtle hip-sag framing, `s10` unfinished `3d/wk` equality bar, missing captions schedule call, and broken floor-grid continuity.
   - Fixed all 12 visual defects (`cut` transitions at `Tx - 0.02`, Frame 0 settle, `ChestRigs.addStationFloors`, `backLen: 316` backrest clearance, front-3/4 `cS9` + `pec@L`/`triceps@L` skin anchors, `s2`/`s5`/`s8`/`s11` cameras, `#ov text` `#f6f3ec` paint-order halos, sustained `s7` lever line, completed `s10` chart/bars, and `.schedule(tl)` on captions), then rebuilt `final.mp4` (`42m32s`, `sha256: 38363b27...`) to `out/fitness/chest-training-guide-landscape.mp4` with cover `out/fitness/chest-training-guide-landscape-cover.png` (`50.89 s`) and `poster.jpg` (`166.867 s`).
3. **Post-Rebuild Verification, Reviews, Publishing & Compound Learning:**
   - Verified rebuilt `final.mp4` across 15 extracted frames, `seams.jpg`, `scene-sheet.jpg`, `cover.png`, `poster.jpg`, `fitness-qa.py` (`frozen=0, cuts=1, motion=0.94, lufs=-17.0`), EBU R128 (`-17.0 LUFS`, `LRA 3.0 LU`, `-1.4 dBFS`), `silencedetect`, `earshot measure`, and direct segment/mix WAV listening.
   - Authored consolidated reviews under `projects/fitness/chest-training-guide/qa/media-review/` (`video-review.json`: `76.8/100`, `audio-review.json`: `82.2/100`, `narration-review.json`: `67.6/100`, `media-review.json` validated against JSON schemas), scored `qa/creative-review.json` (`pass`, `mean 3.88`) and `qa/fitness-review.json` (`mean 7.90, FAIL` on `biomechanical_accuracy: 7` due to open upstream `FR-001`), and generated `publish/` assets (`metadata.json`, `description.md`, `thumbnail.png`).
   - Updated `catalogue/project-progress.md` and rebuilt `out/catalogue.html` (`40` projects, `68` ideas), appended story retro `L18` to [`.claude/skills/story-writer/references/lessons.md`](../../.claude/skills/story-writer/references/lessons.md), reinforced `MGL-002`, `MGL-003`, `MGL-007`, and `MGL-010` in [`docs/motion-graphics-principles.md`](../motion-graphics-principles.md), and updated `MGT-008` in [`docs/motion-graphics-technical-reference.md`](../motion-graphics-technical-reference.md).

## Shortcomings

- TODO: List unverified paths, remaining gaps, failing checks, or compromises.
- **Upstream Kit G3 Gate Failure (`FR-001` / `MC-001`):** `fitness-gates.py` keeps `G3` at `fail` (`rig3d-check barbell-bench-press`: `IK hand target 0.3 units beyond reach (limb fully stretched)` on male lockout in `src/studio/kits/fitness/exercises3d.js`). Left untouched to avoid an out-of-scope runtime kit release mid-project; reflected transparently as `biomechanical_accuracy: 7` in `qa/fitness-review.json`.
- **Human Sign-Off & Live Listen Pending (`MGL-010`):** `qa/fitness-signoff.json` was intentionally omitted; `G1` (`awaiting-human-signoff`), `G3` (`needs_human: true`), and human live playback remain required before public publishing.
- **Local Kokoro Fallback (`fallback_used: true`) & Sequential Audio Critic:** VoiceStudio (`127.0.0.1:3900`) was offline during synthesis (`kokoro 0.9.4` fallback used), and the `audio-critic` subagent (`dcbb7b81`) hit `HTTP 429 RESOURCE_EXHAUSTED`, requiring sequential orchestrator audio rubric execution with direct WAV listening (`0–166.9 s`).
- **Spoken Script & Minor Visual Polish Backlog (`MC-002`–`MC-008`):** `narration-critic` (`67.6/100`) flagged undefined operational terms (`F-01`), `s10` 3-meta-analysis density with a `0.0 s` clause break at `144.375 s` (`F-02`/`A-002`), minor `s3`/`s8` study-scope conflations (`F-03`/`F-08`), and repetitive `"Across/In/Over N studies..."` openers (`F-07`). Minor UI polish remains: white `#ov text` halo slightly thickens white text inside dark badges (`Bench 12 deg`, `30 deg`), `s5` bars sit ~`8 px` from `x=1280`, `160/221` entrance tweens use linear `none` easing, and `scripts/fitness-publish.py` clipped the `c10` myth title at 99 chars while stamping a banner over `"BENCH ANGLE"` in `publish/thumbnail.png`.
- **Unrelated Workspace Debt & Governance Warning:** Pre-existing working tree contains modified files and sibling project folders (`back-training-guide`, `shoulder-training-guide`, `studio-orchestrator`, `scripts/fitness.py`, etc.) from prior sessions; `scripts/session-guard.py govern` retains the pre-existing `[WARN] Script 'scripts/build-catalogue.py' on disk is not registered in catalogue/data/tools/`.

## Learnings

- TODO: Record root causes, verified constraints, and measured observations.
- **Cut Transitions with Independent 3D Camera Cuts:** When Three.js station cameras jump discontinuously at `Tx`, pairing them with multi-frame CSS/GSAP easing transitions (`zoom-through`/`pan`/`push-through`) leaves ghosted outgoing headlines stacked over incoming 3D geometry; synchronized `{ type: 'cut' }` transitions at `Tx - 0.02 s` eliminated all 10 seam collisions (recorded in `MGT-008`).
- **3D Skin Anchors Beat Approximated Offsets:** Projecting 2D `FX.sensor` markers via manual `world(...)` offsets behind prone push-up torsos caused `Chest sEMG` to sit over Tibi's scapula until switching `s9` to a mat-level front-3/4 angle anchored cleanly with `body.anchorOf('pec@L')` and `'triceps@L'` (recorded in `MGT-008`).
- **Word-Budget Pass vs. Cognitive & Acoustic Pause Reality:** Passing `style check` word ceilings still left `s10` packing three meta-analyses into `31` spoken words with a `0.0 s` inter-sentence gap at `144.375 s` (recorded in story retro `L18` and reinforced in `MGL-002`, `MGL-003`, `MGL-010`).
- **Automated `motion-qa` Passing vs. Eye Inspection (`MGL-007`):** `motion-qa.py` exited with `0` objective failures even while `V-001`–`V-012` (clipped labels, wrong sensor placement, incomplete `3d/wk` bar, mesh piercing) were visibly broken in contact sheets, reinforcing mandatory visual frame inspection before sign-off.
- **Scoped Selective Text Halos:** Applying `#f6f3ec` paint-order halos to `#ov text` globally fixes dark-label legibility over cobalt arms and weight plates (`V-006`/`V-007`), but selectors must exclude light text inside dark pills so white badge copy is not artificially thickened.

## Alternate Approaches

- TODO: Document alternatives considered, trade-offs, and when to revisit them.
1. **Fix `src/studio/kits/fitness/exercises3d.js` Immediately vs. Defer to Dedicated `kit-release`:**
   - *Chosen:* Kept `src/studio/` untouched during project finalization and logged `FR-001` / `MC-001` transparently (`biomechanical_accuracy: 7` -> `G3: fail`). Editing shared kit files requires running `studio.py upgrade --all` and archiving superseded renders across all sibling projects (`kit-release`), which is outside single-project production scope under `automate=True`.
   - *Revisit when:* Preparing the next `kit-release` pass across fitness projects, then upgrade and re-render `s3`/`s6` of `chest-training-guide`.
2. **Rewrite `s2`/`s3`/`s8`/`s10` Narration Script vs. Retain HITL-Approved Script & Log Critique Findings:**
   - *Chosen:* Kept the HITL-approved audio/script intact during Phase 4 rebuild because re-cutting narration invalidates `timeline.json`, `words.json`, captions, SFX, and renders while VoiceStudio was offline (`kokoro 0.9.4` fallback active); preserved all `narration-critic` findings (`F-01`–`F-09`) in `media-review.json` and `production-report.md` for owner decision on a v2 revision.
   - *Alternative:* Trigger a Phase 2 script rewrite + local Kokoro re-synthesis (`build-audio.py`) immediately, at the cost of re-building timeline/captions/SFX without VoiceStudio online.
3. **Global `#ov text` Paint-Order Halo vs. Per-Element Halo Class:**
   - *Chosen:* Applied CSS `#ov text` white halo during rapid defect remediation after verifying readability across `s2`, `s3`, `s4`, and `s9`, noting dark-badge thickening (`Bench 12 deg`, `30 deg`) as a P3 polish item (`MC-008`).
   - *Revisit when:* Polishing templates (`templates/projects/fitness-explainer/`) — use a dedicated `.halo-light` class for unboxed labels over dark geometry rather than styling every `#ov text`.
