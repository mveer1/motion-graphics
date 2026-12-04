# Dual-Host 8 GB / 16 GB Portability & Session Summary Skill

- **Date:** 2026-12-04
- **Branch / Commits:** `deva` (ahead of `db5374a`; uncommitted working tree pending final review/commit)
- **Host / Environment:** `apple-silicon-16gb` (Apple M2, 8 cores, 16 GB RAM, macOS 15.4.1; `hyperframes 0.10.15`, `ffmpeg 9.1`, `Blender 5.2.4 LTS`, `kokoro 0.9.4`, `whisper.cpp 1.9.6`)
- **Status:** `completed`

## Topics Covered

1. **Dual-Device Hardware Baselines (`8 GB` & `16 GB` Apple Silicon):**
   - Added [`specs/host-profiles.json`](../../specs/host-profiles.json) and stdlib [`src/pipeline/hostprofile.py`](../../src/pipeline/hostprofile.py) (`resolve_host_profile`, `hyperframes_render_flags`, `default_tts_config`, `collect_doctor_report`, `run_doctor`), registered as `shared-host-profiles` in [`catalogue/data/shared/host-profiles.json`](../../catalogue/data/shared/host-profiles.json).
   - Auto-selects `apple-silicon-8gb` at `<= 12 GB` RAM (`--low-memory-mode` 1 worker, `1.5 GB` reserve) and `apple-silicon-16gb` above `12 GB` (HyperFrames RAM auto-workers, `2.0 GB` reserve), overridable via `MOTION_LAB_HOST_PROFILE=8gb|16gb|auto` while keeping the single `heavy` lock and `<= 1.5 GB` per-worker portability invariants.
   - Propagated host-profile flags and memory advisories into [`scripts/studio.py`](../../scripts/studio.py) (including new `studio.py doctor [--json] [--strict]`), [`scripts/session-guard.py`](../../scripts/session-guard.py), [`scripts/bakeoff.py`](../../scripts/bakeoff.py), [`scripts/render-segments.py`](../../scripts/render-segments.py), [`scripts/scene-revise.py`](../../scripts/scene-revise.py), [`scripts/build-project.sh`](../../scripts/build-project.sh), [`scripts/render.sh`](../../scripts/render.sh), [`scripts/workspace-governance.py`](../../scripts/workspace-governance.py), and [`tests/test-studio.py`](../../tests/test-studio.py), with dedicated coverage in [`tests/test-host-profiles.py`](../../tests/test-host-profiles.py).
2. **Toolchain Fixes & 16 GB M2 Baseline Benchmarks:**
   - Fixed [`src/blender/mlab.py`](../../src/blender/mlab.py) (`engine_id`) for Blender `5.2.4 LTS` `RenderEngine` discovery and hardened [`scripts/visual-director.py`](../../scripts/visual-director.py) (`blender_candidates`, `find_blender`) against `PermissionError` in sandboxed probes.
   - Fixed [`src/pipeline/tts.py`](../../src/pipeline/tts.py) direct-invocation `sys.path` shadowing where `src/pipeline/segments.py` shadowed PyPI `segments`, and updated the default fallback voice from retired `am_adam` to `am_michael`.
   - Recorded 16 GB M2 HyperFrames, Frame Review, Kokoro, and Blender 5.2.4 EEVEE/Cycles Metal benchmarks in [`specs/host-profiles.json`](../../specs/host-profiles.json), [`ARCHITECTURE.md`](../../ARCHITECTURE.md), [`README.md`](../../README.md), [`AGENTS.md`](../../AGENTS.md), [`CLAUDE.md`](../../CLAUDE.md), [`docs/VISION.md`](../../docs/VISION.md), [`docs/visual-engines.md`](../../docs/visual-engines.md), and catalogue tool records (`blender`, `hyperframes`, `session-guard`, `studio-cli`).
   - Added `"uisfx": "^0.4.0"` to [`.claude/skills/real-sfx/vendor/package.json`](../../.claude/skills/real-sfx/vendor/package.json) (with `package-lock.json`).
3. **Unified Voice Presets & Device-Aware VoiceStudio Routing (Concurrent Tree Updates):**
   - Added [`specs/voice-presets.json`](../../specs/voice-presets.json) (`apple-silicon-8gb` -> `mlx-audio/kokoro`, `apple-silicon-16gb` -> `mlx-audio/voxcpm2` with `am_michael` local Kokoro fallback, `am_adam` retired) and updated [`src/pipeline/voicestudio.py`](../../src/pipeline/voicestudio.py), [`src/pipeline/narration.py`](../../src/pipeline/narration.py), [`scripts/build-audio.py`](../../scripts/build-audio.py), [`scripts/voicestudio-tts.py`](../../scripts/voicestudio-tts.py), [`specs/research-spec.json`](../../specs/research-spec.json), [`specs/video-spec.json`](../../specs/video-spec.json), [`.claude/skills/voice-director/`](../../.claude/skills/voice-director/SKILL.md), and [`.claude/skills/voice-studio-use/SKILL.md`](../../.claude/skills/voice-studio-use/SKILL.md).
4. **Session Summary Skill & Antigravity Skill Bridge:**
   - Designed and created the [`session-summary`](../../.claude/skills/session-summary/SKILL.md) skill (`SKILL.md`, `references/summary-template.md`, stdlib helper `scripts/session_summary.py`) plus [`docs/sessions/INDEX.md`](./INDEX.md) and this initial session record.
   - Added [`.agents/skills.json`](../../.agents/skills.json) pointing Antigravity discovery to `.claude/skills` without duplicating skill directories.
   - Registered `skill-session-summary` in [`catalogue/data/skills/session-summary.json`](../../catalogue/data/skills/session-summary.json), [`.agents/skills/INDEX.md`](../../.agents/skills/INDEX.md), [`ARCHITECTURE.md`](../../ARCHITECTURE.md), and [`AGENTS.md`](../../AGENTS.md).

## Shortcomings

- **`tests/test-studio.py` failures (`71` run: `6` failures, `23` errors, `1` skipped):** Directly observed during verification — `CHAI` resolves to `projects/science/masala-chai/v1-recipe`, which currently contains only `audio/` and `src/` (no `project.json` or `src/index.html`). In addition, `test_sigterm_kills_the_whole_job_tree_before_freeing_the_lock` failed (`detached grandchild survived the guard`), and `README.md` notes 12 vs 17 creative-review criteria drift.
- **Pre-existing test and cross-machine path debt (recorded in [`README.md`](../../README.md), not repaired in this session):** `test-audio-stack.py` (`.claude/skills/real-sfx/config.json` still carries a `/Users/mahavir/...` path from the 8 GB host), `test-rig3d.py` (`24/27`), `test-mythic3d.py` (`5/6`, `aegis-fringe`), and `test-motion-primitives.py` (`7/8`, gitignored `snapshots/`).
- **8 GB M2 & VoiceStudio live gaps:** Blender `5.2.4 LTS` and `hyperframes 0.10.15` have not been benchmarked back on the `apple-silicon-8gb` host, a full hybrid Blender+HyperFrames film has not completed on the 16 GB host, and neither live VoiceStudio HTTP synthesis (`specs/voice-presets.json` / `src/pipeline/voicestudio.py` / `scripts/build-audio.py`) nor `test-audio-stack.py` was executed after the concurrent voice-preset edits.
- **Interpreter & sandbox edge cases:** `python3 scripts/studio.py doctor` re-execs to `/opt/homebrew/bin/python3.12` (which lacks `playwright`, `PIL`, `onnxruntime`, `earshot` present in `.venv/bin/python`), and sandboxed runs cannot inspect `/Users/devanshik/Applications/Blender-5.2.4.app` (`[permission-denied]`).
- **Pre-existing governance warning & commit state:** `scripts/build-catalogue.py` remains unregistered in `catalogue/data/tools/` (warning in `workspace-governance.py`), and all edits from this session are currently uncommitted in the working tree awaiting review/commit.

## Learnings

- **Hardware scaling without compromising 8 GB safety:** Centralizing `specs/host-profiles.json` + `src/pipeline/hostprofile.py` allows 16 GB hosts to run HyperFrames auto-workers (~25% faster on 10 s Three.js `how-muscles-grow`: `14.90 s` / `2,849.0 MB` RSS vs `19.93 s` / `1,564.1 MB` under `--low-memory-mode`) while preserving `PSNR: inf` parity on `motion-quality-v1-baseline` (`56.41` avg / `50.14` min PSNR on `how-cdns-make-internet-faster`) and keeping `MOTION_LAB_HOST_PROFILE=8gb` as an instant safety clamp.
- **Blender `5.2.4 LTS` macOS Metal behavior:** First-ever Metal shader compile for EEVEE (`hero-orbit`, 15 frames) took `611.28 s`, after which warm EEVEE GPU drops to `16.64 s` (`395.6 MB` RSS) vs Cycles Metal GPU at `214.05 s` (`1,244.6 MB` RSS). Blender 5.2 also omits `BLENDER_WORKBENCH` from static `enum_items`, requiring `RenderEngine.__subclasses__()` / assignment fallback in `src/blender/mlab.py`.
- **Direct-execution `sys.path` shadowing in `src/pipeline/`:** Running `src/pipeline/tts.py` directly puts `src/pipeline/` on `sys.path[0]`, causing `src/pipeline/segments.py` to shadow the PyPI `segments` package imported by `kokoro`/`misaki` unless `_PIPELINE_DIR` is stripped from `sys.path`. (Candidate note for [`docs/motion-graphics-technical-reference.md`](../motion-graphics-technical-reference.md).)
- **Graceful `PermissionError` handling in tool probes:** Sandboxed environments can reject `Path.glob()` / `Path.is_file()` against `~/Applications/`, so host probes (`visual-director.py`, `hostprofile.py`) must catch `PermissionError` and report `"permission-denied"` cleanly rather than crashing.
- **Single-source skill discovery across Claude Code and Antigravity:** Adding `.agents/skills.json` pointing to `.claude/skills` avoids duplicating skill folders while keeping `workspace-governance.py` Gate 3 happy (`skills` live strictly under `.claude/skills/`).

## Alternate Approaches

1. **Per-session summary files (`docs/sessions/YYYY-MM-DD-<slug>.md`) + `INDEX.md` vs. a single `SUMMARIES.md` document:**
   - *Chosen:* Separate Markdown file per session under `docs/sessions/` linked from `INDEX.md`. Prevents merge conflicts when parallel worktrees (`parallel-session`) finish work, keeps context loading cheap (read `INDEX.md` first, open only relevant sessions), and gives clean per-session `git log`.
   - *Alternative:* One append-only `SUMMARIES.md` with `#anchor` pointers in `INDEX.md`. Simpler single-tab Ctrl/Cmd+F search, worth reconsidering only if sessions stay tiny and single-branch.
2. **Central `hostprofile.py` + `specs/host-profiles.json` vs. ad-hoc RAM checks or always forcing `--low-memory-mode`:**
   - *Chosen:* Spec-driven `hostprofile.py` module shared across all Python and shell entry points, with explicit `MOTION_LAB_HOST_PROFILE` override and standalone fallback inside `session-guard.py`.
   - *Alternatives:* (a) Always forcing `--low-memory-mode` everywhere — simpler, zero branching, but leaves ~25% 3D render speedup on the 16 GB machine unused; (b) inline `sysctl` checks per script — avoids a shared module but guarantees threshold/flag drift across 8+ scripts.
3. **`.agents/skills.json` bridge vs. copying or symlinking skills into `.agents/skills/`:**
   - *Chosen:* `.agents/skills.json` pointing at `.claude/skills`, preserving `.agents/skills/INDEX.md`'s no-duplicate-copy rule.
   - *Alternatives:* Symlinking each skill into `.agents/skills/` (risks Windows clone friction and duplicate-skill confusion) or editing `workspace-governance.py` to scan `.agents/skills/`.
