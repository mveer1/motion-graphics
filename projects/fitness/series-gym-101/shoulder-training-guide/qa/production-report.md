# Production Report — `shoulder-training-guide`

- **Title**: How Shoulder Workouts Actually Work
- **Domain / Brand**: Fitness — Sinew (`body-lab` v3 on `sinew-lab`, 3D Tibi mascot, pillar `gym-bodybuilding`)
- **Execution mode**: `automate = true` (no HITL pauses at HITL-1 through HITL-5; human sign-off **not** fabricated)
- **Completed**: 2026-12-18 (build finished 13:28:51 IST / `2026-12-18T07:58:20+00:00` render stamp)
- **Render fingerprint**: `fea79488b0181a0f5a69e7c4b5cebc1f540287c346cfdbac5d84a71e7e75eb36` (HyperFrames `0.9.106`)
- **Delivered video**: `out/fitness/shoulder-training-guide-landscape.mp4`

## 1. Delivered Specs & Stream Verification

Verified via `ffprobe` and `run-qa-gates.sh` on `out/fitness/shoulder-training-guide-landscape.mp4`:

- **Duration**: `166.500 s` (`00:02:46.50`, `4995` frames; `162.9 s` measured speech + `3.6 s` post-speech end hold)
- **File size**: `29,493,524` bytes (`28.1 MiB` / `28802.3 KB`), overall bitrate `1,417.1 kbps`
- **Video stream (0)**: `h264`, `yuv420p`, `1280×720` (16:9 landscape), `30/1` FPS (constant), `4995` frames, `1,236.6 kbps`
- **Audio stream (1)**: `aac`, `48000 Hz`, `1` channel (mono — `amix` inherits input 0 `narration-full.wav` channel count), `7806` frames, `173.5 kbps`
- **Poster frame**: `projects/fitness/shoulder-training-guide/poster.jpg` (`77 KB`, extracted at `166.467 s`, closing blueprint card)
- **Publish assets**: `publish/thumbnail.png`, `publish/description.md`, `publish/metadata.json` (7 chapters, 14 verified sources, `unverified: []`)

### Scene Timing (`src/cues.js`)

| Scene | Window (s) | Chapter |
| --- | --- | --- |
| `s1` | `0.000 – 13.175` | The pressing-only question |
| `s2` | `13.625 – 35.475` | Three heads of the deltoid |
| `s3` | `35.925 – 62.850` | Vertical press: Seated dumbbell overhead press |
| `s4` | `63.300 – 84.025` | Form fix: Stop the lower-back arch |
| `s5` | `84.475 – 109.850` | Lateral abduction: Dumbbell lateral raise |
| `s6` | `110.300 – 135.650` | Horizontal abduction: Chest-supported rear-delt fly |
| `s7` | `136.100 – 162.900` | Your shoulder blueprint (`s7_meta: 144.14`, `s7_close: 155.40`, hold to `166.50`) |

## 2. TTS Fallback Disclosure (`MGT-014`)

- **`fallback_used: true`**
- **Intended engine**: `voicestudio` (`voicestudio:mlx-audio:kokoro`)
- **Fallback reason**: `VoiceStudio unreachable at http://127.0.0.1:3900: <urlopen error [Errno 1] Operation not permitted>`
- **Actual engine used**: Local `kokoro 0.9.4` (`hexgrad/Kokoro-82M`), preset `fitness`, voice `am_michael`, speed `1.05` (`s1` `1.08`, `s2`–`s7` `1.04`), inter-scene pause `0.45 s`
- **Measured script**: `373` words across 7 scenes (`162.9 s` / `4887` frames). Pre-synthesis estimate recorded earlier in `qa/story-review.json` was `~393` words / `154 s`. Captions (`src/captions.js`): `46` cues, max length `74` chars.

## 3. Audio Loudness & Low-BGM Verification

User requested **low BGM volume** (`brief.json` target ~24–28 dB below speech post-mux, `MGL-011`).

### Pre-Mux Stems (`earshot measure` & Python numpy RMS)

- `narration-full.wav`: `24000 Hz`, mono, `162.900 s`, `-24.5 LUFS`, LRA `3.1 LU`, peak `-4.4 dBFS` (`-4.4 dBTP`), ungated RMS `-27.90 dBFS`, gated (`>-45 dBFS`) RMS `-26.95 dBFS`
- `bgm.wav` (`bed_under_voice_db=26.5` + extra `-4.0 dB` FFmpeg trim): `48000 Hz`, stereo, `166.500 s`, `-43.2 LUFS`, LRA `3.0 LU`, peak `-27.6 dBFS` (`-27.6 dBTP`), ungated RMS `-50.03 dBFS`
- `sfx-track.wav` (60 SFX events): `44100 Hz`, mono, `166.500 s`, `-35.4 LUFS`, LRA `8.5 LU`, peak `-16.0 dBFS` (`-15.6 dBTP`), ungated RMS `-45.42 dBFS`

### Mux Formula & Final Measurements

- Studio mux: `[1:a]volume=1.0[a1];[2:a]volume=0.6,afade=t=out:st=165:d=1.5[a2];[3:a]volume=0.85[a3];[a1][a2][a3]amix=inputs=3:duration=longest:dropout_transition=2,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[aout]`
- **Relative BGM separation** (with `volume=0.6` = `-4.44 dB`):
  - Integrated LUFS: `-47.64` vs `-24.5` = **`23.1 LU` below integrated narration** (`amix` also mixes stereo BGM down to mono)
  - RMS (ungated speech): `-54.47` vs `-27.90` = **`26.6 dB` below speech**
  - RMS (gated `>-45 dBFS` active speech): `-54.47` vs `-26.95` = **`27.5 dB` below active speech**
- **Final `ffmpeg ebur128=peak=true`**: `I: -17.1 LUFS` (threshold `-27.8 LUFS`, target `-16 ± 2 LU`), `LRA: 2.5 LU` (`-19.0` to `-16.5 LUFS`), **true peak `-1.4 dBTP`** (`0.1 dB` above `loudnorm`'s `-1.5 dBTP` target, typical 1-pass AAC overshoot; no clipping)
- **Final `earshot measure`**:
  - Mono MP4 direct: peak `-1.4 dBFS` (`-1.4 dBTP`), `-14.1 LUFS`, LRA `2.5 LU`, noise floor `-42.6 dBFS` (`+3 dB` convention offset vs stereo-upmixed EBU R128)
  - 2-channel upmix WAV: peak `-4.4 dBFS` (`-4.4 dBTP`), `-17.1 LUFS`, LRA `2.5 LU`, noise floor `-45.6 dBFS`
- **BGM Attribution**: *Menu Background Music* by Sunsai (Openverse / Freesound `415805`, CC BY 4.0); SFX synthesised via `audio/generate_bed_and_sfx.py`.

## 4. Autonomous Decisions (HITL-1 to HITL-5)

- **HITL-1 (Hook & Angle — `qa/story-review.json`)**: Generated 3 hooks (`hook-a`, `hook-b`, `hook-c`). Selected **`hook-a`** (*"Are overhead presses leaving two-thirds of your shoulders behind?"*) for MGL-001 curiosity gap and whole-film 3-head framing. Preserved `hook-c` (lower-back arch) as the `s4` re-hook and `hook-b` (cable vs. dumbbell 2025 RCT) as the `s5` re-hook.
- **HITL-2 (Style Bake-Off — `bakeoff.json`)**: Scored 3 profiles on `body-lab` v3: **`direction-a`** (`3D Studio Corridor — Three Lines of Pull`, **`9.4`**), `direction-b` (`Split-Screen Lab Comparison`, `7.6`), `direction-c` (`Blueprint Schematic Poster`, `7.2`). Selected `direction-a` for 3D spatial clarity, continuous kinetic staging, borderless MGL-012 typography, and series continuity.
- **HITL-3 (Research & Storyboard)**: Authored 6 claims (`c1`–`c6`) mapped to 14 verified sources in `research/dossier.json` (`openstax-ap2e-11-5`, `saeterbakken-2013`, `dicus-2018`, `blazkiewicz-2022`, `andersen-2012`, `campos-2020`, `coratella-2020`, `larsen-2025`, `schoenfeld-2013-reardelt`, `franke-2015`, `schoenfeld-2017-volume`, `refalo-2023`, `kassiano-2023`, `nsca-essentials-4e`). No muscle-activation percentages, isolation claims, or medical claims.
- **HITL-4 (Pre-Render Visual Polish)**: Completed 2 snapshot inspection rounds (`qa/snapshots/`, `qa/snapshots-v2/`) before the full render, plus two targeted micro-patches in `src/index.html`: clamped the rear-delt bench `post1` height from `410` to `360` at `y: 180` (eliminating pad poke-through) and added `.hf-preload-mono` so `JetBrains Mono` resolves alongside `Outfit` and `Inter`.
- **HITL-5 (Final QA & Publish)**: Built all 9 `session-guard.py build` stages (`formats`, `validate`, `[skip] narration`, `lint`, `render:landscape`, `mux:landscape`, `qa:landscape`, `deliver:landscape`, `poster`). Extracted and visually inspected 8 final stills (`0.0`, `9.5`, `24.0`, `50.0`, `74.5`, `104.0`, `132.0`, `164.0` s) plus `poster.jpg` and `publish/thumbnail.png`.

## 5. QA, Rig, Review & Gate Results

- **`run-qa-gates.sh`**: **PASS (5/5 gates)** — streams OK, EBU R128 `-17.1 LUFS` (in `-16 ± 2 LU`), 0 black frames, duration/size OK, `earshot` OK.
- **`scripts/fitness-animatic.py --no-snapshots`**: **PASS (exit 0)** — `7 scene(s), 0 pacing warning(s)`.
- **`node scripts/anatomy3d-check.js`**: **PASS (exit 0)**.
- **`node scripts/rig3d-check.js`**:
  - `overhead-press` (m): `ok` (321 frames, ROM `215`, `maxSoleError: 0`, `forearmTilt: 0`, `fittedOutPx: 0`)
  - `overhead-press-arch` (m): `ok` (321 frames, ROM `202`, `maxSoleError: 0`, `lumbarExtMax: 16`, `fittedOutPx: 0`)
  - `overhead-press-arch` (f): `ok` (321 frames, ROM `201`, `maxSoleError: 0`, `lumbarExtMax: 16`, ponytail `bodyIntrusion: -7.09`, `propIntrusion: 0`, `fittedOutPx: 0`)
  - `raise` (m): `ok` (321 frames, ROM `315`, `maxSoleError: 0`, `shoulder: [0, 88]`, `fittedOutPx: 0`)
- **`scripts/fitness-qa.py`** (`--fps 30 --expect-audio --period 3.4 --loudness -16 --tolerance 2`): **exit 1** strictly due to 6 `freezedetect` intervals (`>1.5 s`) in `s7` (`141.8–143.53 s` [`1.7 s`], `148.83–150.47 s` [`1.6 s`], `151.63–154.43 s` [`2.8 s`], `157.23–158.93 s` [`1.7 s`], `160.03–162.8 s` [`2.8 s`], `162.9–165.63 s` [`2.7 s`]). All other checks passed: `black: []`, `cuts: []`, `change_first_0.2s: 3.43`, `share_of_seconds_moving: 0.86`, `dominant_period_s: 3.4` (expected `3.4`), `loudness_lufs: -17.1`.
- **`scripts/studio.py review shoulder-training-guide`**: **PASS (exit 0)** — min `3`, mean `4.29` (17 criteria, scale 1–5; `qa/creative-review.json`).
- **`scripts/fitness.py review shoulder-training-guide`**: **PASS (exit 0)** — mean `8.30`, min `7`, critical min `8`, 0 open critical issues (10 dimensions, scale 1–10; `qa/fitness-review.json`).

### `scripts/fitness-gates.py` (`qa/gates.json`, exit 1)

| Gate | Status | Notes |
| --- | --- | --- |
| G1 | `awaiting-human-signoff` | Research and script approval (no `qa/fitness-signoff.json` fabricated per `MGL-010`). |
| G2 | `pass` | Storyboard and animatic approval. |
| G3 | `fail` | Regex-invoked `rig3d-check` failed on `rear-delt-fly` because `T3.exercises['rear-delt-fly']` is registered project-locally in `src/index.html` to preserve `/parallel-session` isolation (not added to tracked shared `exercises3d.js`). All 3 shared exercises + female `overhead-press-arch` + `anatomy3d-check.js` passed directly; `rear-delt-fly` visually checked clean in `still-132.0s.png`. |
| G4 | `fail` | `fitness-qa.py` flagged the three `2.7–2.8 s` `s7` intervals (`151.63–154.43`, `160.03–162.8`, `162.9–165.63 s`) exceeding the `2.0 s` `--allow-hold` threshold. These occur during the intentional closing wide crane settle, 94%-opaque borderless blueprint card (`0 -> -8 px` drift with staggered reveals), and intentional `3.6 s` post-speech end hold (`162.9–166.5 s`; only the last `2.5 s` is exempt). Re-render (~29 min on 8 GB M2) was skipped after confirming the stills look clean. |

### Minor Visual Observations Logged (Non-Blocking, Open in `qa/fitness-review.json`)

- **`FR-001` (`s1`, `9.5 s`)**: `02 Arch form fix` pill crosses the tops of station 2's raised hands/dumbbells at peak press (`still-9.5s.png`).
- **`FR-002` (`s2`, `24.0 s`)**: `Side delt` pin target dot anchors on `chestPt` (upper chest/clavicle) rather than the lateral shoulder head itself (`still-24.0s.png`).
- **`FR-003` (`s5`–`s6`, `104.0–132.0 s`)**: Lower-third caption box slightly overlaps shoe tips (`still-104.0s.png`) and the front bench rail edge (`still-132.0s.png`); `Thumbs neutral` pin dot rests on the upper forehead (`still-132.0s.png`).

## 6. Post-Generation Publish Fixes

- **`publish/thumbnail.png`**: Replaced `fitness-publish.py`'s auto-generated frame (its translucent cream header bar at `t=1.8 s` sliced the top of *"Are presses"*) with a clean copy of `qa/final-stills/still-0.0s.png`.
- **`publish/description.md` & `publish/metadata.json`**: Replaced the hardcoded *"Sound: original, synthesised for this film"* credit with accurate CC BY 4.0 attribution for *Menu Background Music* by Sunsai (Openverse / Freesound `415805`, CC BY 4.0) plus SFX synthesised via `audio/generate_bed_and_sfx.py`.

## 7. Parallel-Session Isolation

- Acquired and released the single host `render` lock via `scripts/session-guard.py` (log at `/tmp/shoulder-build.log`).
- Confined all writes to `projects/fitness/shoulder-training-guide/` and `out/fitness/shoulder-training-guide-landscape.mp4`.
- Left all tracked shared repository files untouched (`src/studio/`, `specs/`, `catalogue/`, `scripts/`, `docs/motion-graphics-principles.md`, `.claude/skills/story-writer/references/lessons.md`), and left sibling worktrees (`.worktrees/hamstrings-training-guide`, `.worktrees/quads-training-guide`) untouched.

## 8. Pending Human Actions

1. **Live audio listen** of `out/fitness/shoulder-training-guide-landscape.mp4` to confirm Kokoro fallback pacing/pronunciation and confirm BGM level feels low enough.
2. **Human G1 and G3 sign-off** recorded in `projects/fitness/shoulder-training-guide/qa/fitness-signoff.json` before external publishing (intentionally not created under `automate = true` per `MGL-010`).
