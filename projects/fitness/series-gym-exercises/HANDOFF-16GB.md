# Handoff Prompt — `series-gym-exercises` (16 GB Apple Silicon Render Host)

> **From:** 8 GB Apple Silicon M2 sessions (`2026-12-21`) — **Phase 1, Phase 2, 3D rig engineering (`Studio.version = 1.20.0`), `exercises.json` completion (44 records), `studio.py upgrade --all` (79/79), and provisional Phase 3 composition/SFX templates (35/35) complete!**  
> **To:** 16 GB Apple Silicon M2 session — **VoiceStudio `voxcpm2` narration, Whisper `small.en` `words.json`, `studio.py captions`, snap `src/cues.js` & `audio/generate_bed_and_sfx.py`, visual `rig3d-stills.py` + `frame-review.py` contact sheets, final `studio.py build` renders, `media-critic`, `fitness-qa`, and human `G1`/`G3` sign-off.**  
> **Gold Standard:** `projects/fitness/series-gym-exercises/romanian-deadlift/` (portrait `720×1280 @ 30 fps`, `38.6 s`, off-white `#F6F3EC`, sharp unboxed typography, `sharp-thin` bare captions with `#C2381F` highlight, `upbeat-loop` CC0 BGM 24–28 LU below speech, VoiceStudio `voxcpm2` `demo0001` `podcast`).  
> **Canonical rules:** `projects/fitness/series-gym-exercises/SERIES-INSTRUCTIONS.md` · `projects/fitness/series-gym-exercises/RESEARCH-SUMMARY.md` · `docs/motion-graphics-principles.md` · `docs/motion-graphics-technical-reference.md` · `.claude/skills/studio-orchestrator/SKILL.md` · `.claude/skills/fitness/SKILL.md`.  
> **2026-12-22 update:** runtime is now `1.20.1` in every project (`studio.py upgrade --all`); in all 36 templates the floor datum moved to the neutral `RULE` grey and the `s5` mistake path to dashed slate `#4A4E60` (crimson is accent/highlight only, `MGL-012`); `studio.py build` now levels the mix with one measured constant gain instead of a dynamic `loudnorm` (`MGL-011`). The one-off `temp-prompt-21-12-2026.md` was removed (its work is summarised below).

---

## 1. What Is Already Completed & Verified on the 8 GB Host (`2026-12-21`)

### Pre-production (Phase 1 & 2)
- All **35 exercises** + gold-standard **`romanian-deadlift`** (**36 total members**) registered in `projects/fitness/series-gym-exercises/series.json`.
- `romanian-deadlift/brief.json` trailing commas fixed (lines 35, 48, 70, 77, 89) -> `studio.py series validate fitness/gym-exercises` passes cleanly! *(Pre-existing schema-content mismatches in RDL's hand-built `brief.json` / `storyboard.json` / `duration_sec: 45` vs `38.6` remain untouched — 7 errors reported honestly by `studio.py validate romanian-deadlift`.)*
- `SERIES-INSTRUCTIONS.md` updated to match current `.gitignore` and `MGT-013`.
- Every one of the 35 initiated projects has `project.json`, `brief.json`, `fitness.json`, `research.json`, `research.md`, `research/dossier.json` (83 unique Europe PMC-verified PMIDs), `beatmap.json`, `storyboard.json` (`40.2–48.1 s`, 0 adjacent `opening_cam`/`opening_mg` repeats), `src/narration.json` (plain beginner language, 0 jargon hits), and `qa/story-review.json` (`3` distinct hook directions, `"verdict": "in-progress"` pending owner `HITL-2`/`HITL-3`).

### 3D Rig Engineering & Runtime Release (`Studio.version = 1.20.0`)
1. **Fixed `barbell-bench-press` lockout reach bug** in `src/studio/kits/fitness/exercises3d.js` (`buildBenchBarbell`): Tibi 0.8.0's shoulder girdle moved `shL/shR` slightly away at lockout, pushing the wrist target `0.3` (m) / `0.2` (f) units beyond the `239`-unit IK reach cap. Clamped `rT` safely against the moved shoulder joint (leaving `lockFlex: 15` intact so `tests/test-rig3d.py` anchor strings stay valid).
   - Pure-Node `rig3d-check.js`: **`ok` male**, **`ok` female**, **`ok` legacy** (`0` failures; `forearmSide: 2.42/2.07`, `wristBend: 3.32/2.94`, `lockoutOverShoulder: 4.6/4.32`, `rackClearance: 32`, `gripToShoulder: 1.97/2.1`, `chestGapMin: -0.36/-0.38`, `flareBottom: 45.09/44.42`).
2. **Added 12 new `assets/fitness/data/exercises.json` records** (+ upgraded 5 pre-existing 2D records `dumbbell-fly`, `rear-delt-fly`, `incline-curl`, `overhead-triceps-extension`, `dip` to full 3D schema + verified dossier sources; **44 total exercises**, zero `\d+\s*%` strings, valid `muscles.json` IDs; `hammer-curl` keeps `brachioradialis` in `secondary` and `dead-bug` keeps `transversus-abdominis` in `secondary` to satisfy `fitness.py check` 3D role audit).
3. **Ported 10 `series-gym-101` custom stations + adapted 2 (+ 1 fault rig) + built 5 brand-new rigs (+ 1 fault rig) in `src/studio/kits/fitness/exercises3d.js`** (neutral `T3.colors.*` steel/pad palette, prefixed keys `p + key`):
   - **Ported (10):** `incline-dumbbell-press`, `dumbbell-chest-fly`, `rear-delt-fly`, `barbell-ez-bar-curl`, `hammer-curl`, `incline-dumbbell-curl`, `overhead-triceps-extension`, `skull-crusher`, `chest-dip`, `cable-triceps-pushdown`
   - **Adapted (2 + 1 fault):** `bulgarian-split-squat` (+ `bulgarian-split-squat-valgus`), `walking-lunge`
   - **New (5 + 1 fault):** `barbell-bent-over-row` (+ `barbell-bent-over-row-bob`), `face-pull`, `goblet-squat`, `hanging-leg-raise`, `dead-bug`
   - **Pure-Node `rig3d-check.js`:** **19/19 `ok` male**, **19/19 `ok` female** (`0` failures across continuity, phase speed, activation/colour steps, reach, leg reach, sole contact, limits, equipment, framing, and ponytail intrusion/seek-order!).
4. **`kit-release` complete:**
   - `Studio.version` bumped `'1.19.1'` -> **`'1.20.0'`** in `src/studio/studio-core.js`, `catalogue/data/shared/studio-runtime.json`, and `catalogue/data/shared/fitness-kit.json` (`last_verified: "2026-12-21"`).
   - `src/studio/kits/fitness/library.js` regenerated.
   - `python3.12 scripts/studio.py upgrade --all`: **79 of 79 project(s) upgraded** to `1.20.0` (10 previously rendered MP4s archived into `renders/history/`: 8 `series-gym-101` films, `romanian-deadlift`, and `lifting-faster-runner`).

### Provisional Phase 3 Composition & SFX Templates (35/35 Projects)
Every one of the 35 newly initiated projects now has:
- `fitness.json` updated with verified `rig3d`, `"rig3d_status": "ready"`, dedicated `exercise_id` (`bulgarian-split-squat`, `walking-lunge`), and `fault_rig3d` where a paired fault rig exists.
- `src/cues.js` — tagged `PROVISIONAL`, populated from `storyboard.json` (`duration`, `s1..s6`, symbolic `w.*` cue anchors).
- `src/index.html` — `#F6F3EC` off-white sharp minimal `sinew-lab`, portrait `720×1280 @ 30 fps`, exact `#studio-format` + synced `_studio/` scripts, radial hairline grid + neutral rule-grey floor datum, single continuous 3D Tibi (`gender: 'm'`, frame 0 mid-rep via `at: -1.15`), unique `opening_camera` (7 types) + unique `opening_motion_graphic` (8 vector modes), unboxed `Outfit 300` title wipe (`opacity: 0.9` on frame 0), zero boxes/outlines/pills/slide notations (`MGL-012`), valid rig bone anchors (`'hips'`, never `'pelvis'`), `>= 0.55 s` muscle effort ramps, `s5` dashed slate `#4A4E60` ghost (mistake) -> solid `#0F766E` (fix) overlay, `s6` wide pullback with **continuous linear slow orbit (`'none'`)**, unboxed `Sinew •` + `"General education, not medical advice."`, `Studio.comp.captions(root, window.STUDIO_CAPTIONS || []).schedule(tl)` honoring `caption_lane` (`upper` shifts `s3/s5/s6` text clear down to `y = 264`).
- `audio/generate_bed_and_sfx.py` — template matching `romanian-deadlift` (`ROOT = HERE.parents[4]`, `mood='playful'`, `bgm_track='upbeat-loop'`, `bed_under_voice_db=22.0`, `sfx_peak=0.16`, `fade_out=1.6`, zero whooshes, symbolic event timestamps ready to snap to Whisper `audio/words.json`).

### Verified Scoreboard (`2026-12-21`, 8 GB Host)
- `node --check src/studio/kits/fitness/exercises3d.js`: **PASS**
- `node scripts/rig3d-check.js barbell-bench-press` (`m`, `f`, `legacy`): **PASS (3/3)**
- `node scripts/rig3d-check.js` (19 new/adapted/fault rigs, `m` & `f`): **PASS (19/19 m, 19/19 f)**
- `python3.12 scripts/fitness.py check`: **`0 error(s)`**
- `python3.12 scripts/fitness.py sculpt --check`: **`sculpt-data.js is current`**
- `python3.12 tests/test-fitness.py`: **36/36 OK**
- `python3.12 tests/test-studio-runtime.py`: **11 run, OK (2 skipped)**
- `python3.12 scripts/motion-catalogue.py validate`: **`[PASS]`** *(4 pre-existing mythic-tale reference warnings)*
- `python3.12 scripts/workspace-governance.py`: **`[PASS] All 8 governance gates passed`** *(1 pre-existing warning: `scripts/build-catalogue.py` unregistered)*
- `python3.12 scripts/studio.py series validate fitness/gym-exercises`: **`[PASS] Series is consistent.`**
- `python3.12 scripts/studio.py validate <slug>` (36 projects): **35/36 PASS**, `romanian-deadlift` FAIL (7 pre-existing content-schema mismatches left untouched)
- `python3.12 scripts/studio.py direction <slug>` (36 projects): **36/36 exit 0 (0 warnings)**
- Static template audit (35 projects) + `py_compile` (35 `generate_bed_and_sfx.py`): **0 issues**
- `hyperframes lint` spot-check (`incline-dumbbell-press/src`, `dead-bug/src`): **`0 error(s), 2 warning(s)`** each (`composition_file_too_large` 365 lines + `_studio/studio-base.css` `z-index: -1`)

---

## 2. What Was Intentionally NOT Run on This 8 GB Host (Your Job on 16 GB Mac)

- **VoiceStudio `voxcpm2` narration** (`mlx-community/VoxCPM2-8bit`, `profile_id="demo0001"`, `effect_preset="podcast"`, `allow_fallback: false`).
- **Whisper `small.en` `audio/words.json` alignment** and `studio.py captions <slug> --timing words` (`sharp-thin` preset).
- **Running `audio/generate_bed_and_sfx.py`** to write `audio/bgm.wav` and `audio/sfx-track.wav`.
- **Visual 3D rig inspection (`rig3d-stills.py`)**, full 45-rig `rig3d-check.js` suite, `anatomy3d-check.js`, and `tests/test-rig3d.py` patch tests (only targeted 20-rig Node checks were run here!).
- **HyperFrames `frame-review.py` contact sheets** and **`studio.py build` renders** for all 35 MP4s (and re-render of `romanian-deadlift` if desired after `1.20.0` bump).
- **`media-critic`**, **`fitness-qa` on rendered MP4s**, and **human `G1`/`G3` sign-offs** (`qa/fitness-signoff.json`, `qa/story-review.json` `"verdict": "complete"`).

---

## 3. Exact 16 GB Host Checklist (Start Right Here!)

1. **Pre-flight & owner confirmations (one-time):**
   - Run `python3.12 scripts/studio.py doctor` and confirm VoiceStudio (`voicestudio voices list`, `GET http://127.0.0.1:3900/health` ok, `voxcpm2` loaded).
   - Human listen check on `assets/audio/bgm/playful/upbeat-loop.wav` (CC0 1.0, `57.64 s`, confirm zero vocals/tags).
   - Confirm HITL-2 hook picks and HITL-3 summary approval inside each `qa/story-review.json` (`hook.directions`; the recommended option is pre-marked `"chosen": true` as a suggestion only). Flip `"verdict": "complete"` only after owner confirmation (`MGL-010`).
   - Vary per-scene `speed` in `src/narration.json` before synthesis (`MGL-003`): drafts sit at `1.05–1.07` throughout; slow the first execution cue and the mistake-vs-fix scene.
   - Run full regression checks once if desired: `python3.12 scripts/session-guard.py run render -- node scripts/rig3d-check.js`, `--gender f`, `node scripts/anatomy3d-check.js`, `python3.12 tests/test-rig3d.py`.
   - Visually inspect **newly ported/adapted/built 3D rigs** via `python3.12 scripts/fitness.py rig3d stills <rig_id>` (especially `incline-dumbbell-press`, `dumbbell-chest-fly`, `rear-delt-fly`, `barbell-ez-bar-curl`, `incline-dumbbell-curl`, `overhead-triceps-extension`, `skull-crusher`, `chest-dip`, `cable-triceps-pushdown`, `bulgarian-split-squat`, `walking-lunge`, `barbell-bent-over-row`, `face-pull`, `goblet-squat`, `hanging-leg-raise`, `dead-bug`, and `barbell-bench-press` lockout)! Check grips, cables, bench/pad clearances, and framing before batch rendering.
   - Note: `src/index.html` currently uses one continuous `T3.scene` Tibi for all 35 templates; optionally swap in `fault_rig3d` poses on `s5` where listed in `fitness.json` (e.g., `push-up-sag`, `pull-up-short`, `lat-pulldown-swing`, `barbell-bent-over-row-bob`, `seated-cable-row-rock`, `one-arm-row-twist`, `overhead-press-arch`, `squat-blocked`, `leg-press-deep`, `bulgarian-split-squat-valgus`, `leg-extension-misaligned`, `deadlift-rounded`, `leg-curl-short`).
   - Note: `barbell-hip-thrust` — verify exact CI typography against 2026 correction notice `PMID:43017308` if ever adding numeric CIs on screen.
2. **Per-video Phase 3–4 loop (sequential under `heavy_lock`):**
   - `python3.12 scripts/build-audio.py <slug> --provider voicestudio --model voxcpm2 --profile-id demo0001 --effect-preset podcast --no-fallback` (verify `"fallback_used": false`).
   - Whisper `small.en` -> `audio/words.json` (verify spelling against `src/narration.json`, `MGT-003`).
   - `python3.12 scripts/studio.py captions <slug> --timing words` (`sharp-thin` preset).
   - Update `storyboard.json` scene times, `project.json` `duration_sec`, `src/index.html` `data-duration`, `src/cues.js` exact `w.*` word timings, and `audio/generate_bed_and_sfx.py` exact word-snapped events (**never** run `beatmap.py storyboard --force` per `MGT-005`).
   - Run `python3.12 audio/generate_bed_and_sfx.py` (`upbeat-loop` -> `24–28 LU` below speech post-mux, `MGL-011`).
   - `python3.12 scripts/studio.py formats <slug>` + `python3.12 scripts/studio.py validate <slug>` + `python3.12 scripts/frame-review.py <slug> --fonts google` — inspect **every** contact sheet by eye (`MGL-007`)!
   - `python3.12 scripts/studio.py build <slug>` (`< /dev/null`; mux = 48 kHz stereo `amix normalize=0`, then one measured constant gain to `-16 LUFS` with a peak-only `alimiter`, via the `level:<format>` step; poster + cover export).
   - `python3.12 scripts/fitness-qa.py <final.mp4> --expect-audio` + `python3.12 scripts/fitness-gates.py <slug>` + `media-critic` + `series.json` status update (`"shipped"`) + `python3.12 scripts/build-catalogue.py`.
   - **Mandatory Human Gate (`MGL-010`):** live human audio listen + named human `qa/fitness-signoff.json` (`G1` & `G3`) before publishing.
   - *(Note: the 10 pre-existing films archived into `renders/history/` during `upgrade --all` — including `series-gym-101` and `romanian-deadlift` — only need re-rendering when updating published deliverables.)*

---

## 4. Copy-Paste Starter Prompt for the 16 GB Mac Session

```text
Continue production for projects/fitness/series-gym-exercises/ on this 16 GB Apple Silicon host.

First read:
1. projects/fitness/series-gym-exercises/HANDOFF-16GB.md
2. projects/fitness/series-gym-exercises/RESEARCH-SUMMARY.md
3. projects/fitness/series-gym-exercises/SERIES-INSTRUCTIONS.md
4. docs/motion-graphics-principles.md and docs/motion-graphics-technical-reference.md
5. Gold standard: projects/fitness/series-gym-exercises/romanian-deadlift/

Already done & verified on 8 GB host (Studio.version 1.20.0):
- All 36 series members registered; series validate PASS; romanian-deadlift/brief.json trailing commas fixed.
- barbell-bench-press lockout reach bug fixed in exercises3d.js (ok on m, f, and legacy rig3d-check).
- 10 series-gym-101 stations ported + 2 adapted (+ -valgus) + 5 brand-new 3D rigs (+ -bob) built; 19/19 ok on male AND female rig3d-check.
- 12 new records added + 5 upgraded in assets/fitness/data/exercises.json (44 total); library.js rebuilt; fitness.py check 0 errors; test-fitness 36/36 OK; test-studio-runtime 11 OK (2 skipped); motion-catalogue PASS; workspace-governance PASS (8/8).
- studio.py upgrade --all upgraded 79/79 projects to 1.20.0 (10 prior renders archived in renders/history/).
- All 35 initiated projects have provisional src/cues.js, src/index.html (unique opening cam/MG, #F6F3EC, sharp unboxed MGL-012, caption_lane-aware), and audio/generate_bed_and_sfx.py (upbeat-loop, 22 dB pre-mux); 35/36 studio.py validate PASS (only RDL's pre-existing brief/storyboard schema), 36/36 direction exit 0 (0 warnings), hyperframes lint 0 errors on spot-checks.

Your job:
1. Run studio.py doctor + confirm VoiceStudio (voxcpm2, demo0001, podcast, --no-fallback) + run rig3d-stills visual checks on the 17 new/ported/fixed 3D rigs before batch rendering.
2. Ask me to confirm upbeat-loop human listen check, HITL-2 hooks + HITL-3 summaries, and batch order.
3. Execute HANDOFF-16GB.md §3 step 2 sequentially under heavy_lock (voxcpm2 -> Whisper words.json -> sharp-thin captions -> snap cues.js & generate_bed_and_sfx.py -> frame-review contact sheets -> studio.py build -> fitness-qa/gates + media-critic -> human G1/G3 sign-off).
```
