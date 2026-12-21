# Motion Graphics Technical Reference

Implementation-specific rules, verified tool behaviours, and repository workflow constraints moved out of [`motion-graphics-principles.md`](motion-graphics-principles.md). Consult this file when building, rendering, debugging, or maintaining Motion Lab projects.

These notes are deliberately separate from creative principles. Paths, commands, and runtime behaviours are repository-specific; revalidate them when the toolchain changes. A measured value from one project is not automatically a universal default.

## Index

1. [HyperFrames assets and snapshots](#1-hyperframes-assets-and-snapshots)
2. [Narration timing and caption alignment](#2-narration-timing-and-caption-alignment)
3. [Animation runtime and storyboard safety](#3-animation-runtime-and-storyboard-safety)
4. [Audio mix calibration](#4-audio-mix-calibration)
5. [Voice selection](#5-voice-selection)
6. [Fitness 2D/3D production](#6-fitness-2d3d-production)
7. [Heavy jobs and worktree handling](#7-heavy-jobs-and-worktree-handling)
8. [Project status and upgrades](#8-project-status-and-upgrades)
9. [Repository and reference-media hygiene](#9-repository-and-reference-media-hygiene)

---

## 1. HyperFrames assets and snapshots

### MGT-001 — Keep runtime inputs self-contained

- Serve project images from `src/assets/`; HyperFrames serves the `src/` tree, so paths outside it can break in the rendered project.
- Declare bundled font families literally in page CSS/HTML. Do not declare the font family only through a CSS variable; the snapshot/runtime path may fall back to a system font.
- Run `studio.py sync --force` before snapshotting so `_studio/` contains the current source files.
- Run `hyperframes transcribe` with a throwaway `--dir` so transcript output does not pollute project state or render fingerprints.

**Former entry:** `MGL-007`. **Observed in:** `hyperframes-render-pitfalls.md`; `caption-design-system.md`.

---

## 2. Narration timing and caption alignment

### MGT-002 — Derive cue timing from measured audio

- Time visual and caption cues from measured speech pauses and alignment data (`audio/timeline.json`, `audio/words.json`), not character-count estimates.
- Before the first render, compare each scene's visual event timestamps against the measured audio timeline. Include closing and quote tails.
- Character-count estimates drift; the audio timeline is the timing source of truth.

**Related principle & former entry:** [`MGL-004`](motion-graphics-principles.md#mgl-004--keep-visuals-responsive-to-the-spoken-story); former `MGL-008`. **Observed in:** `hyperframes-render-pitfalls.md`; `lessons-polya-recurrence-build.md`; `project-lifting-faster-runner-pilot-2026-11-28.md`.

### MGT-003 — Rebuild narration and verify transcript text after edits

- Author `research.json` `acoustic_guidance` and/or `project.json` `audio.voice_preset` (`specs/voice-presets.json`) before running `build-audio.py`.
- Select a curated `voice_preset` (or pass one explicit single `--voice` ID); do not pass a blended voice string. Primary synthesis runs via VoiceStudio (`kokoro` on 8 GB hosts, `voxcpm2` on 16 GB hosts) and falls back to local Kokoro with a prominent fallback notice and `fallback_used: true` in `audio/timeline.json`. If the VoiceStudio API (`127.0.0.1:3900`) is unavailable, try starting it by running `voicestudio voices list` in the terminal before accepting fallback.
- Narration currency is fingerprinted against `audio/timeline.json` (`src/pipeline/narration.py`, `scripts/build-audio.py`): editing `src/narration.json`, `tts_text`, `voice_preset`, provider/model/profile, voice, or speed re-synthesizes only changed scenes (archiving replaced audio under `audio/history/`); in legacy/manual workflows without currency metadata, delete stale `narration-full.wav` before rebuilding so synthesis is not skipped.
- Treat Whisper alignment text as timing assistance, not script truth. Check captions against the approved script and restore intended spellings when Whisper changes written numbers to digits or introduces phonetic respellings.

**Former entry:** `MGL-008`. **Observed in:** `hyperframes-render-pitfalls.md`; `project-rule-of-72-2026-11-29.md`.

---

## 3. Animation runtime and storyboard safety

### MGT-004 — Make animation state deterministic under seek

- Do not stack conflicting transforms or `svgOrigin` settings on the same SVG `<g>` or `translate()` element. Give each element one clear transform owner.
- HyperFrames seeks may use `totalTime(t, true)`, which suppresses GSAP `onUpdate` callbacks. Do not rely on those callbacks to update Three.js state during a seek; use deterministic pure-time setters (for example, the established `T3.bind` path).
- When an entrance uses `immediateRender: false`, define the element's initial hidden state explicitly to prevent a first-frame flash.

**Former entry:** `MGL-020`. **Observed in:** `hyperframes-render-pitfalls.md`; `project-3d-tibi-2026-11-12.md`; `project-rule-of-72-2026-11-29.md`.

### MGT-005 — Protect signed-off storyboards from destructive regeneration

- Do not run `beatmap.py storyboard --force` after story sign-off. It can overwrite approved `why` fields, beats, and caption lanes.
- Revisit the storyboard deliberately and preserve signed-off decisions when regenerating downstream assets.

**Former entry:** `MGL-020`. **Observed in:** `hyperframes-render-pitfalls.md`.

---

## 4. Audio mix calibration

### MGT-006 — Measure voice, music, and effects in the actual mix

- Calibrate the background bed against measured pre-mux narration RMS and account for any mux attenuation.
- Measure SFX relative to dialogue; do not reuse a template normalization value without checking whether it masks speech.
- One observed project used SFX peaks near `0.16` (approximately 12 dB below voice) as a better starting point than a template value of `0.55`. Treat `0.16` as a project-derived starting point only—not a universal preset. Verify by measurement and listening.

**Status:** Candidate calibration note; evidence is limited to one project.

**Former entry:** `MGL-015`. **Observed in:** `hyperframes-render-pitfalls.md` — template SFX normalization placed effects too close to dialogue.

---

## 5. Voice selection

### MGT-007 — Respect the current owner voice constraint

- Do not use the Kokoro `am_adam` voice (or `am_adam` blends) for new films.
- Use `.claude/skills/voice-director/SKILL.md` (`specs/voice-presets.json`) to pick an approved preset (`am_michael`, `af_bella`, `bf_emma`, `bm_george`, `am_echo`, `am_onyx`, or `voxcpm2` `profile_id`/`instruct` on 16 GB Macs) and record it explicitly rather than inheriting `am_adam` from an older `project.json`.
- This is an owner-specific production constraint, not a general claim about the voice model. Change it only when the owner supersedes the ruling.

**Former entry:** `MGL-018`. **Owner ruling:** `feedback-dont-use-am-adam-voice.md` (2026-11-30).

---

## 6. Fitness 2D/3D production

### MGT-008 — Solve framing and continuity around the body and equipment

- Solve 3D poses and camera framing from physical contact points, while keeping critical joints and the subject inside portrait caption-safe bounds.
- Insert 2D equipment groups before Tibi in the composition order so equipment does not unexpectedly occlude the character.
- Run a motion-only continuity pass with overlays hidden, in addition to `rig3d-check` and `anatomy3d-check`. Overlays can hide pose or colour discontinuities.
- Anchor 2D anatomical/sEMG pins via skin-surface rig anchors (for example `body.anchorOf('pec@L')` / `'triceps@L'`) viewed from an unoccluded angle rather than projecting across occluded back/hip geometry, and replicate floor grids across split or secondary 3D stations so ground continuity holds frame-wide.
- When 3D cameras cut directly at scene boundaries (`Tx`), pair DOM layers with synchronized `{ type: 'cut' }` exits/entrances (and always chain `.schedule(tl)` on `Studio.comp.captions(...)`), using `stroke-paint-order` halos on `#ov text` selectively so bright borders do not thicken text inside dark SVG pills.

**Former entry:** `MGL-010`. **Observed in:** `project-sinew-fitness-brand.md`; `project-3d-lower-body-2026-11-12.md`.
**Former entry:** `MGL-010`. **Observed in:** `project-sinew-fitness-brand.md`; `project-3d-lower-body-2026-11-12.md`; `chest-training-guide` (2026-12-11).

---

## 7. Heavy jobs and worktree handling

### MGT-009 — Serialize resource-heavy work on the constrained host

- Run heavy `render`, `tts`, and `analysis` jobs under the host lock through `session-guard.py`.
- Put `--slug` and `--cwd` before the resource name when invoking `session-guard.py run`; incorrect ordering can run work in the repository root.
- Serialize Chromium, Kokoro, and analysis jobs on the 8 GB host to avoid memory contention.

**Former entry:** `MGL-009`. **Observed in:** `session-guard-worktree-gotchas.md`; `hyperframes-render-pitfalls.md`.

### MGT-010 — Merge worktree outputs with the session workflow

- Before merging, inspect `git status` in the main worktree.
- End parallel sessions with `session-end --merge`. Do not substitute a plain `git merge` when the worktree contains gitignored renders, audio, or `out/*.mp4` files; those outputs may not be carried into the main worktree.

**Former entry:** `MGL-009`. **Observed in:** `session-guard-worktree-gotchas.md`.

---

## 8. Project status and upgrades

### MGT-011 — Keep project status consistent across worktrees

- Update `catalogue/project-progress.md` in the same session whenever project status changes.
- Before reporting completion, inspect the main worktree and every `.worktrees/*` directory. Confirm candidate `final.mp4` files with `ffprobe`; do not treat dangling `out/` symlinks as completed renders.

**Former entry:** `MGL-011`. **Owner ruling:** `feedback-project-progress-file.md` (2026-11-06).

### MGT-012 — Ship shared runtime and template fixes without preserving stale outputs

- Do not defer a `src/studio/`, `specs/format-presets.json`, or style-template improvement merely to avoid making earlier renders stale.
- Apply the upgrade, run `studio.py upgrade --all`, and archive superseded renders under `renders/history/`.

**Former entry:** `MGL-019`. **Owner ruling:** `feedback-upgrades-not-blocked-by-stale-videos.md` (2026-11-05).

---

## 9. Repository and reference-media hygiene

### MGT-013 — Track active projects and media; keep history, caches, and legacy series out of git

- Per the current `.gitignore` policy, active `projects/`, `out/`, and `assets/audio/` **are tracked** in git so projects and outputs sync cleanly across machines (superseding the earlier `2026-11-19` tool-only ruling).
- Keep superseded and ephemeral paths out of git: `projects/**/renders/history/`, `projects/**/audio/history/`, `out/storytelling/`, `out/**/archive/`, legacy top-level `series/*`, caches (`.hyperframes/`, `.cache/`, `snapshots/`), `.locks/`, `.worktrees/`, `/prompts/`, and secrets.
- When moving a project into `series-<slug>/`, move the entire folder (e.g., `python scripts/studio.py series move <series> <project>`), since `git mv` only moves tracked files.

**Former entry:** `MGL-022`. **Updated:** 2026-12-21 to match `.gitignore` (supersedes `feedback-git-holds-tool-only.md`, 2026-11-19).

### MGT-014 — Keep downloaded third-party reference media outside tracked paths

- Store downloaded reference thumbnails, captions, and scratch media caches outside tracked repository directories.
- Quote only short, verified excerpts when documenting external reference material.

**Status:** Candidate hygiene note; evidence is limited to one source (`2026-11-28`).

**Former entry:** `MGL-012`. **Observed in:** `reference-youtube-channel-research-method.md` (2026-11-28).

---

## Source-entry disposition

The original 22 entries (`MGL-001`–`MGL-022`) were consolidated, split by concern, and renumbered cleanly into `MGL-001`–`MGL-010` (`motion-graphics-principles.md`) and `MGT-001`–`MGT-014` (this reference):

| Former ID | Disposition | Current ID(s) |
|---|---|---|
| `MGL-001`, `MGL-013` | Merged into hook principle | `MGL-001` |
| `MGL-002` | Retained | `MGL-002` |
| `MGL-003` | Retained | `MGL-003` |
| `MGL-004` | Retained (timing check also in tech ref) | `MGL-004`, `MGT-002` |
| `MGL-005` | Retained, renumbered | `MGL-007` |
| `MGL-006` | Retained, renumbered | `MGL-008` |
| `MGL-007` | Moved to technical reference | `MGT-001` |
| `MGL-008` | Moved & split into technical reference | `MGT-002`, `MGT-003` |
| `MGL-009` | Moved & split into technical reference | `MGT-009`, `MGT-010` |
| `MGL-010` | Moved to technical reference | `MGT-008` |
| `MGL-011` | Moved to technical reference | `MGT-011` |
| `MGL-012` | Moved to technical reference | `MGT-014` |
| `MGL-014` | Retained, renumbered | `MGL-006` |
| `MGL-015` | Moved to technical reference | `MGT-006` |
| `MGL-016` | Retained, renumbered | `MGL-009` |
| `MGL-017` | Retained, renumbered | `MGL-005` |
| `MGL-018` | Moved to technical reference | `MGT-007` |
| `MGL-019` | Moved to technical reference | `MGT-012` |
| `MGL-020` | Moved & split into technical reference | `MGT-004`, `MGT-005` |
| `MGL-021` | Retained, renumbered | `MGL-010` |
| `MGL-022` | Moved to technical reference | `MGT-013` |

The full incident-level evidence remains in the original `memory/` retrospectives and review records. It is intentionally not duplicated here.
