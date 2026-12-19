# Production Report: `chest-training-guide` — *How Chest Workouts Actually Work*

- **Date:** 2026-12-11
- **Mode:** `studio-orchestrator` (`automate=True`, Phase 3e–4 completion after critique-fix rebuild)
- **Deliverable:** [`renders/landscape/final.mp4`](../renders/landscape/final.mp4) and [`out/fitness/chest-training-guide-landscape.mp4`](../../../out/fitness/chest-training-guide-landscape.mp4) (`1280x720 @ 30 fps`, `166.90 s`, H.264 + AAC 48 kHz mono, SHA-256 `38363b27688b36b9d6c8bc92ac25a2e93ed051cfbff32458f1fba21380fb44be`)
- **Chosen Cover / Poster:** [`out/fitness/chest-training-guide-landscape-cover.png`](../../../out/fitness/chest-training-guide-landscape-cover.png) (`50.89 s` `s4` incline hero) · [`poster.jpg`](../poster.jpg) (`166.867 s` closing checklist)

---

## 1. Mandatory Notices & Human Sign-Off Status

> [!WARNING]
> **Local Kokoro Fallback Used (`fallback_used: true`):** Per [`audio/timeline.json`](../audio/timeline.json), VoiceStudio was unreachable at `http://127.0.0.1:3900` (`Connection refused`), so all 11 voice clips (`163.90 s`, `347` word tokens, `am_michael`) were synthesized via local Python `kokoro 0.9.4` (`hexgrad/Kokoro-82M`). Direct listening across all timeline intervals confirmed clean intelligibility and pronunciation, **but human live-speaker listening is still required before publishing** (or re-synthesize via `build-audio.py` once VoiceStudio is running).

> [!IMPORTANT]
> **Human Gates Required (`MGL-010` — Never Automated):** `qa/fitness-signoff.json` was intentionally **not** written. Per [`qa/gates.json`](gates.json), **`G1` (`awaiting-human-signoff`)** and **`G3` (`fail` + `needs_human: true`)** require a named human reviewer to approve research/script accuracy, anatomy/biomechanics, and live audio.

---

## 2. Automated Gate & QA Results (Post-Rebuild `38363b27...`)

| Check | Result | Measured Details |
|---|---|---|
| `studio.py validate chest-training-guide` | **PASS** | Schema & story consistent; experimental capabilities noted; script `hook-preamble` + `10/11` character notices previously waived at HITL |
| `motion-qa.py composition` / `project` | **`technical_pass=True`** | `0` objective failures, `16` measured warnings (`6` small eyebrow/footer notes, `10` low-occupancy holds), `1` waived (`caption-band`); `999` tweens |
| `frame-review.py` (pre-build spot + s9) | **PASS** | `0` errors (`4` brief `0.2 s` caption-word warnings); updated `s9` `f00-t129.00.png` `0` errors / `0` warnings |
| `hyperframes lint .` | **PASS** | `0` error(s), `2` warning(s) (`composition_file_too_large`, `negative_z_index`) |
| `run-qa-gates.sh` (during `studio.py build`) | **PASS** (5/5) | `1280x720 @ 30 fps`, `166.90 s`, `44838.8 KB`, `2200.8 kbps`, EBU R128 **`-17.0 LUFS`** (target `-16 ± 2`), `LRA 3.0 LU`, True Peak **`-1.4 dBFS`**, `0` black gaps |
| `fitness-qa.py --expect-audio` | **PASS (`ok`)** | `frozen=0`, `cuts=1`, `motion=0.94`, `lufs=-17.0` |
| `studio.py review chest-training-guide` | **PASS** | [`qa/creative-review.json`](creative-review.json): 17 criteria scored (`min: 3`, **`mean: 3.88`**) |
| `fitness.py review chest-training-guide` | **FAIL** (transparent) | [`qa/fitness-review.json`](fitness-review.json): `mean: 7.90`, `biomechanical_accuracy: 7 < 8` due to open upstream kit issue `FR-001` (`exercises3d.js` `barbell-bench-press` IK reach) |
| `fitness-gates.py chest-training-guide` | **G1** human · **G2** PASS · **G3** FAIL · **G4** PASS | `G3` fails on shipped upstream `src/studio/kits/fitness/exercises3d.js` `barbell-bench-press` (`0.3` units beyond reach at male lockout) + `FR-001`, plus `needs_human: true`; `anatomy3d-check`, `press`, `push-up`, `push-up-sag` all pass |

---

## 3. Critique-and-Fix Cycle (`automate=True`)

1. **Initial Multi-Domain Critic Pass:**
   - `narration-critic` (`845e63e5`): `67.6 / 100` (`usable_with_revisions`, `F-01`..`F-09`).
   - `video-critic` (`b1f4d79e`, pre-fix render): `64.0 / 100` (`usable_with_revisions`, `V-001`..`V-012`).
   - `audio-critic` (`dcbb7b81`): hit HTTP `429 RESOURCE_EXHAUSTED`; executed sequentially per `media-critic` fallback rules with full listening across `0–166.9 s` (`seg-00-15.wav`..`seg-151-167.wav` + rebuilt mix windows `rebuilt-s3-s4-seam.wav`, `rebuilt-s5-gap.wav`, `rebuilt-tail.wav`) and FFprobe/FFmpeg/Earshot verification (`audio-review.json`: **`82.2 / 100`**, `strong`).
2. **Fixes Implemented & Rebuilt (`src/chest-rigs.js`, `src/index.html`):**
   - **`V-001` / `V-011` (Seams & s9 Opening):** Replaced overlapping slow DOM transitions (`zoom-through`/`pan`/`push-through`) with crisp synchronized `{ type: 'cut' }` transitions at `Tx - 0.02 s` and immediate incoming entrances (`seams.jpg` clean across all 10 seams); restored Frame 0 hero settle (`0.0s -> 0.2s` ROI diff < 3.0) and caption `.schedule(tl)`.
   - **`V-002` (s9 Sensor & Camera):** Switched `s9` camera (`cS9`) to mat-level front-three-quarter view and anchored `Chest sEMG` / `Triceps sEMG` to skin-surface anchors (`pec@L` / `triceps@L`), verified crisp in `f12-t129.0.png`.
   - **`V-003` / `V-006` / `V-007` (Framing, Halos & Pill Clearance):** Widened `s5` Smith camera (`dist: 1960`), centered hairline divider/`8-WK RCT` pill, constrained right wrap cleanly inside `1280 px` (`f06-t065.0.png`), widened `s2` camera (`dist: 1120`) to keep crown/hand inside frame, and added `#f6f3ec` paint-order halos on `#ov text` (`s2`, `s3` forearm label, `s4`, `s9`).
   - **`V-004` / `V-005` / `V-008` / `V-009` / `V-010` / `V-012`:** Sustained `r⊥ lever arm` through `s7` (`f09-t102.0.png`), completed all three `WORK MATCHED` bars left of `x=584` cleanly by `149.25 s` in `s10` (`f14-t149.8.png`), lowered `s8` camera (`el: 3`) with hip-sag ruler clearance, replicated station floor grids across 3D scenes via `ChestRigs.addStationFloors`, shortened backrest `backLen` (`390 -> 316`) so `s4` ponytail clears behind bench (`cover.png`), and widened `s11` camera (`az: 42, dist: 1740`) (`poster.jpg`).
3. **Post-Rebuild Consolidated Media Review ([`qa/media-review/media-review.json`](media-review/media-review.json)):**
   - **Video:** **`76.8 / 100`** (`usable_with_revisions`) · **Audio:** **`82.2 / 100`** (`strong`) · **Narration:** **`67.6 / 100`** (`usable_with_revisions`) · Overall: `usable_with_revisions` / `revise_before_release`.
   - Resolved all 6 Whisper ASR glitches handed off by `narration-critic` as clean spoken audio upon direct listening (`major`, `peaked`, `Wait:`, `steadied`, `triceps`).

---

## 4. Publishing Bundle & Remaining Release Items

- **Generated Bundle (`projects/fitness/chest-training-guide/publish/`):**
  - [`publish/metadata.json`](../publish/metadata.json): `2` titles, `11` timestamped chapters, `16` verified PubMed/OpenStax/NLM references (`unverified: []`), synthetic voice & Tibi credits, non-medical-advice disclaimer, hashtags, and `s8` short-form clip candidate.
  - [`publish/description.md`](../publish/description.md) and [`publish/thumbnail.png`](../publish/thumbnail.png).
  - *Publish Note:* `scripts/fitness-publish.py` truncated the `c10` myth title at 99 chars and overlaid a semi-opaque top banner at `1.8 s` over `"BENCH ANGLE"`; use [`out/fitness/chest-training-guide-landscape-cover.png`](../../../out/fitness/chest-training-guide-landscape-cover.png) (and full unclipped title copy) when uploading to YouTube.
- **Recommended Next Actions Before Public Release (`MC-001`–`MC-008`):**
  1. **Kit Fix (`P1`, `MC-001` / `FR-001`):** Fix `X3['barbell-bench-press']` male lockout bar reach (`0.3` units beyond reach) in `src/studio/kits/fitness/exercises3d.js`, release via `kit-release`, upgrade project, rebuild, and re-run `fitness-gates.py`.
  2. **Optional Script Revision (`P1`, `MC-002`–`MC-005`):** Expand undefined spoken terms (`near failure`, `split sets`, `scaled push-ups`, `hard sets`), unpack `s10`'s three meta-analyses with a pause at `144.375 s`, tighten `s3`/`s8` study-scope phrasing, and re-synthesize with VoiceStudio running.
  3. **Human Sign-Off (`MGL-010`):** Watch [`out/fitness/chest-training-guide-landscape.mp4`](../../../out/fitness/chest-training-guide-landscape.mp4), listen live to verify Kokoro `am_michael` delivery, and record human `G1` & `G3` approval in `qa/fitness-signoff.json`.
  4. **Optional Polish (`P3`, `MC-007`–`MC-008`):** Exclude `.dark-badge` text from `#ov text` white halo stroke, add `+12 px` right padding on `s5` bars, and convert linear `none` UI entrance eases to `power2.out`.

---

## 5. Learnings Logged

- **Story Writer Retro (`L18`):** Appended to [`.claude/skills/story-writer/references/lessons.md`](../../../.claude/skills/story-writer/references/lessons.md).
- **Motion Graphics Principles:** Reinforced `MGL-002`, `MGL-003`, `MGL-007`, and `MGL-010` in [`docs/motion-graphics-principles.md`](../../../docs/motion-graphics-principles.md) (validated via `mgl.py validate`).
- **Technical Reference:** Updated `MGT-008` in [`docs/motion-graphics-technical-reference.md`](../../../docs/motion-graphics-technical-reference.md).
