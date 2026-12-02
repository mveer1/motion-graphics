# Motion Lab

A local, low-memory pipeline that turns a project folder (`projects/<category>/<slug>/`) into narrated explainers and short-form videos on one Apple Silicon Mac. Everything runs locally: GSAP 3.12.5 and Three.js r158 are vendored in `src/studio/vendor/`, caption fonts are bundled with HyperFrames (headless Chrome) for HTML + GSAP + Three.js + SVG rendering, Kokoro speaks the narration, FFmpeg assembles the result, and scripted gates check it.

Evidence labels used below: **Verified** (read in the workspace), **Observed** (executed and measured on 2026-12-01 unless dated earlier), **Inferred**, **Unknown**. Historical 2026-11-02 audit evidence and Mermaid diagrams: [docs/architecture-audit.md](docs/architecture-audit.md). Business goals: [docs/VISION.md](docs/VISION.md). Hard production rules: [AGENTS.md](AGENTS.md). Design reference: [ARCHITECTURE.md](ARCHITECTURE.md) section 0. Agent entry point: [CLAUDE.md](CLAUDE.md).

## 1. Project overview

Purpose ([docs/VISION.md](docs/VISION.md)): produce our own narrated explainers and short-form social videos in technology, finance, science, history, mathematics, news, fitness and exercise science (Sinew), mythology, and storytelling (`specs/categories.json`, 9 categories). Motion graphics only, synthetic narration, local rendering. Quality is premium craft plus accurate explanation; speed is not a priority.

Every video is exactly one of three forms (`specs/video-types.json`, guide [docs/video-forms.md](docs/video-forms.md), each with a 15 s margin at both ends), and `studio.py new` requires `--type`:

| Form | Platform, format | Nominal length | Allowed with margin |
|---|---|---|---|
| `short` (short-form micro explainer) | `instagram-reels` / `youtube-shorts`, portrait | 20–60 s (45 preferred) | 15–75 s |
| `mid` (mid-form focused explainer) | `instagram-reels` portrait, or `youtube` / `linkedin` landscape | 60–180 s | 45–195 s |
| `long` (long-form documentary or deep dive) | `youtube`, landscape (portrait when brief asks), told in chapters, rendered in resumable segments | 5–12 min | 285–735 s |

The old ids `reel`, `long-reel` and `youtube` are still accepted as `short`, `mid` and `long`. Any form can be a member of a series, and one series may mix forms. `studio.py validate` errors when a typed project falls outside its type's platform, format or length window; older briefs without `deliverables.video_type` only get a warning.

Workspace inventory (Verified, 2026-12-01): `projects/` is grouped by category (`projects/<category>/<slug>/`) and holds 35 top-level project roots (29 studio projects, 6 legacy/multi-version groups; `projects/`, `series/`, `out/`, and `prompts/` are gitignored because git holds the tool only). Currently active studio renders (`studio.py renders` + `ffprobe` Observed): `out/technology/how-cdns-make-internet-faster-portrait.mp4` (720×1280, 45.4 s, AAC 48 kHz) and `out/technology/type-a-url-landscape.mp4` (1280×720, 112.5 s, AAC 48 kHz), each with a `-cover.png` still, plus `out/style-samples-reel-portrait.mp4`, `out/fitness/lab-3d-review/*.mp4`, archived studio renders in `out/<category>/archive/`, and legacy explainers under `out/<category>/<group>/`. Older explainers (`btree-database-indexing`, `distributed-consensus-raft`, `neural-network-learning`, `china-market-crash`, `masala-chai`, `paper-plane-field-notes`) keep versioned folders without a top-level `project.json`.

## 2. Workspace capabilities

| Capability | State |
|---|---|
| Multi-format layout composed per format (landscape 1280×720, portrait 720×1280 with `safe_area.bottom = 0.234`, square 1080×1080, 30 fps) | Verified in `specs/format-presets.json` and `src/studio/studio-core.js` (`1.19.0`) |
| Deterministic runtime: seeded RNG, one paused GSAP timeline, lint bans `Math.random`, timers, infinite repeats | Verified (`studio.py validate`, `tests/test-studio-runtime.py` 11/11 pass) |
| Narration & word-timed captions: Kokoro (`python3.12`), 24 kHz mono, optional `smart` prosody (`kokoro-smart-tts-skill`), Whisper word alignment (`studio.py captions --timing words`), 5 caption presets & lanes | Verified in code (`specs/caption-presets.json`, `docs/caption-design.md`, `tests/test-short-form.py`) |
| Capability catalogue (16 collections): 10 libraries, 68 effects, 60 recipes, 25 primitives, 30 compositions, 15 styles, 9 style templates, 10 project templates (3 on disk), 24 design profiles, 96 reference techniques, 64 sources, 53 skills (49 local), 45 tools, 6 agents, 6 integrations, 14 shared | Verified (`workspace-governance.py` 7/7 pass, `motion-catalogue.py validate` pass); all 15 styles and 9 style templates are `experimental` |
| Creative-intelligence, direction & explanation layers: beat maps, style bake-off, design KB, asset engine, single-scene re-render, explanation devices (`studio-explain.js`), shot grammar & repetition QA (`studio.py direction`) | Committed in git; `tests/test-creative-intelligence.py` (61/61), `test-explanation-devices.py` (14/14), `test-direction.py` (18/18) pass |
| Sinew fitness (`fitness*`, `body-lab`, Cobalt Sculpt 2D `2.3.0`, Three.js r158 3D `anatomy3d` `1.6.0` / `tibi3d` `0.9.0`) & Mythic Tales (`mythic-tales`, `mythic-figure-designer`, `Studio.kit.mythic` `0.5.0`, `mythic3d.py`) | Verified (`test-fitness.py` 34/34, `test-mythic.py` 7/7, `test-mythic3d.py` 6/6 [4 skipped]); `test-rig3d.py` has 24/27 passing (3 failures) |
| Visual engines & frame rate: HyperFrames compositor, vendored Three.js r158, Blender `5.2.4 LTS` plate pipeline (`visual-director.py`), native & probed HFR (`frame-rate.py`) | Experimental; Blender `5.2.4` not installed on this Mac (`visual-director.py doctor`); `test-visual-director.py` (22/22, 1 skipped) & `test-frame-rate.py` (23/23) pass |
| Technical, preview & editorial QA: 5 technical gates, Playwright `frame-review.py`, `studio.py script`, `motion-qa.py`, 17-criterion `creative-review.json`, read-only critic cluster (`media-critic` + 3 specialists) & `motion-graphics-learning` (`docs/motion-graphics-principles.md`) | Verified (`frame-review.py` Playwright available in `.venv`; `test-studio-runtime.py` passes) |
| Series (`sequential` or `collection`) & video forms (`short`, `mid`, `long`) with platform/format/length enforcement and segmented render (`render-segments.py`) | Verified (`test-video-forms.py` 17/17 pass); segmented render tested on a 22 s film; **no 5–12 minute `long` film built yet** (`docs/video-forms.md`) |
| Posters & Catalogue page: `poster.jpg` + `poster.json` inside each project/version folder (37 posters present), `out/catalogue.html` poster grid + editable Ideas sheet (`docs/project-ideas.md`) | Verified (`scripts/poster.py`, `scripts/build-catalogue.py`) |
| Dedicated LaTeX equation morpher | **Missing**: `studio-explain.js` covers interactive equations (`Studio.comp.equation`), while Manim (`tool-manim`) remains `proposed` only |

## 3. Verified technology stack

| Layer | Tool | Version / location |
|---|---|---|
| Renderer | HyperFrames | `0.9.106`, global npm (`/opt/homebrew/bin/hyperframes`); Chrome in `~/.cache/hyperframes` |
| Animation & 3D | GSAP, Three.js | GSAP `3.12.5` & Three.js `r158` vendored in `src/studio/vendor/`; runtime `Studio.version = '1.19.0'` |
| Narration | Kokoro | `0.9.4`, Homebrew `python3.12` (`/opt/homebrew/bin/python3.12`, not `.venv`) |
| Transcription | HyperFrames Whisper / whisper-cli | `hyperframes transcribe` + `/opt/homebrew/bin/whisper-cli` |
| Assembly, QA | FFmpeg / ffprobe | `9.0.2` (`/opt/homebrew/bin/ffmpeg`) |
| Acoustic QA, SFX | Earshot | `1.0.0` (`tools/earshot` submodule, installed in `.venv/bin/earshot`) |
| Sound library | Openverse (keyless), Clipwing skills (`tools/clipwing-skills` submodule) | |
| Preview browser | Playwright | Installed in `.venv` (`.venv/bin/playwright`) |
| Python | `.venv` `3.12.16` (torch, numpy, scipy, librosa, Pillow, jsonschema, earshot, playwright) | `python3` on PATH should not be used for ML/Kokoro |
| Node | `24.22.1` | |
| Optional / not installed | Blender `5.2.4 LTS` (`visual-director.py install-blender`), `ruff`, `pytest` (not in `.venv`), `kokoro`/`misaki` (in Homebrew `python3.12`, not `.venv`) | |

No lockfile exists. `pyproject.toml` does not declare kokoro, misaki, or playwright.

## 4. Architecture overview

```mermaid
flowchart LR
    brief --> storyboard --> comp[src/index.html + vendored _studio runtime]
    storyboard --> narr[narration.json] --> audio[Kokoro + ffprobe timeline]
    comp --> validate[studio.py validate] --> lock[render lock]
    lock --> render[hyperframes render, 1 worker]
    render --> mux[ffmpeg mux + loudnorm 48 kHz]
    audio --> mux
    mux --> qa[5 QA gates] --> out[out/category/slug-format.mp4] --> review[creative review]
```

Two tracks share one toolchain: **studio projects** (`project.json`, driven by `scripts/studio.py`) and **legacy projects** (no `project.json`, driven by `scripts/build-project.sh`). Each delegates to the other for the other's kind, so keep both working.

## 5. Pipeline execution flow

Studio project: `brief.json` → optional `research.json`/`research.md` (or fitness `research/dossier.json`) → `story-writer` (`beatmap.json`, `storyboard.json`, `src/narration.json`, `qa/story-review.json`) → `audio/` & `studio.py captions --timing words` → `src/index.html` (+ generated `index.<format>.html`, optional `visual-plan.json` plates) → `validate` / `script` / `direction` / `frame-review` / `motion-qa` → `build` → `review` (+ optional `media-critic` & `motion-graphics-learning`).

`studio.py build` plan (Verified, `build_plan`): `formats` → `validate` → `narration` (fingerprint-checked against `audio/timeline.json`, skips if current) → `plates` (when `visual-plan.json` has Blender plates) → `lint` → per format: `render` (via `render-segments.py` when `duration_sec > 180`; stamped, writes `visuals.partial.mp4` then promotes) → `mux` (`amix` + `loudnorm` + 48 kHz resample) → `qa` (`run-qa-gates.sh`) → `deliver` (`out/<category>/<slug>-<format>.mp4`) → `cover` (`out/<category>/<slug>-<format>-cover.png` when `qa/story-review.json` names `packaging.cover`) → `poster` (`poster.jpg`). The build runs under the shared host lock. `python3 scripts/build-catalogue.py` then refreshes `out/catalogue.html`.

Legacy stages 0 to 9 (research dossier, narration, composition, foley, lint, render, mux, QA) are unchanged; see `ARCHITECTURE.md`.

## 6. Directory structure

```text
.
├── CLAUDE.md AGENTS.md ARCHITECTURE.md TODO.md   # agent rules, design reference, open decisions
├── docs/                 # VISION.md, architecture-audit.md, motion-graphics-principles.md, motion-graphics-technical-reference.md, handbooks, project-ideas.md
├── specs/                # 32 JSON schemas, registries & guides (brief, storyboard, project, video-types, presets, shot-grammar, …)
├── catalogue/            # data/ (16 collections) + schemas/ (12) + index.json
├── src/
│   ├── studio/           # canonical runtime 1.19.0 (core, draw, type, motion, compositions, rig, film, explain, styles/, kits/, vendor/)
│   ├── pipeline/         # projects, tts, narration, captions, direction, devices, hooks, scriptlint, style_templates, segments, tweens, framerate, hostlock, assets/
│   ├── fitness/tibi/     # Python master for 2D Cobalt Sculpt Tibi
│   └── blender/          # Blender plate kit (mlab.py, run_plate.py, mythic3d/)
├── scripts/              # 37 CLIs: studio.py, fitness*.py, visual-director.py, frame-rate.py, frame-review.py, motion-qa.py, session-guard.py, build-catalogue.py, …
├── templates/            # project templates (3), blender plate templates (4), research-template.{json,md}
├── projects/<cat>/<slug>/ # brief, project, storyboard, poster.jpg, src/_studio/, audio/, qa/, renders/ (gitignored)
├── series/               # series.json groupings (gitignored)
├── out/<cat>/            # delivered videos, -cover.png, archive/, catalogue.html, index.html (gitignored except .gitkeep)
├── reference/            # reference-video caches, never delivered: analysis/, design-dna/, design-kb/ (gitignored)
├── tools/                # earshot (1.0.0), clipwing-skills (git submodules)
├── assets/ logs/ archive/ tests/
├── .claude/              # 49 skill folders under skills/ + 2 subagent definitions under agents/
├── .locks/ .worktrees/   # shared host lock; parallel-session worktrees (gitignored)
└── .venv/                # Python 3.12 environment (gitignored)
```

## 7. Component responsibilities

| Component | Owns |
|---|---|
| `scripts/studio.py` | project lifecycle, validation, build plan and execution, script/direction lints, captions, review rubric, series, style templates |
| `src/studio/` | canonical composition runtime (`1.19.0`) + kits (`fitness`, `mythic`) + vendored GSAP/Three.js; copied into `src/_studio/` and SHA-locked |
| `catalogue/` + `motion-catalogue.py` | what capabilities exist (16 collections) and their approval state |
| `scripts/build-audio.py`, `src/pipeline/tts.py` | narration synthesis and timeline (`kokoro-smart-tts-skill` opt-in via `audio.prosody`) |
| `scripts/session-guard.py`, `src/pipeline/hostlock.py` | unified `heavy` host lock (`render`, `tts`, `analysis`) and git-worktree sessions |
| `.claude/skills/video-assembler/scripts/run-qa-gates.sh` | technical QA gates (5 gates) |
| `scripts/motion-qa.py`, `frame-review.py` | measured motion QA and Playwright preview checks |
| `scripts/fitness.py`, `fitness-*.py`, `rig3d-*`, `anatomy3d-*` | Sinew fitness planning, dossier/review, 2D/3D rig/anatomy QA, animatic & publishing helpers |
| `scripts/visual-director.py`, `frame-rate.py`, `myth-*.py` | scene engine routing & Blender plates, HFR native/interpolation workflow, mythic sources & 3D turnarounds |
| `.claude/skills/{media,video,audio,narration}-critic` + `motion-graphics-learning` | read-only post-render review cluster & principles log (`docs/motion-graphics-principles.md`, paired with `docs/motion-graphics-technical-reference.md`) |
| `.claude/skills/workspace-steward` + `workspace-governance.py` | 7-domain placement policy and drift detection |

## 8. Execution and development workflow

Setup once: `git submodule update --init --recursive && source .venv/bin/activate && pip install -e tools/earshot`.

```bash
python scripts/studio.py new <slug> --template illustrated-explainer --type short --category history   # --type short|mid|long is required
python scripts/studio.py validate <slug>
python scripts/studio.py script <slug> [--probe]
python scripts/studio.py direction <slug>
python scripts/frame-review.py <slug> --fonts google   # Playwright contact sheets
python scripts/studio.py build <slug> --dry-run        # plan only, runs anywhere
python scripts/studio.py build <slug>                  # render host: takes the render lock itself
python scripts/studio.py review <slug> --init          # then score qa/creative-review.json (17 criteria)
python scripts/studio.py poster <slug>|--all           # poster.jpg (build already does this)
python3 scripts/build-catalogue.py                     # refresh out/catalogue.html
```

Use `.venv/bin/python` for these. Domain/feature CLIs: `scripts/fitness.py`, `scripts/visual-director.py`, `scripts/frame-rate.py`, `scripts/myth-sources.py`, `scripts/mythic3d.py`. Legacy: `./scripts/build-project.sh <slug>`. Catalogue: `python scripts/motion-catalogue.py search "<intent>"`. Governance after any component change: `python scripts/workspace-governance.py`.

Build behaviour to know (Verified): a render whose composition tree, assets, format, fps or quality changed since it was rendered prints `[stale]`, archives the previous render (`renders/history/` & `out/<category>/archive/`), and re-renders to `visuals.partial.mp4` before promoting. Unstamped legacy renders are reused until `studio.py renders <slug> --archive --unstamped`. Narration is re-made per changed scene when `src/narration.json`, voice, speed, or prosody changed since `audio/timeline.json` was written (replaced clips go to `audio/history/`), and the build stops with exit 3 if timing shifted (`--allow-narration-shift` overrides).

## 9. Concurrency model

One heavy job at a time (permanent: VISION.md fixes the 8 GB machine). `session-guard.py` and `src/pipeline/hostlock.py` hold a single `heavy` `fcntl.flock` lock (or `msvcrt` on Windows test hosts) with a FIFO queue in one `.locks/` directory shared across every git worktree; killing a holder terminates its process tree cleanly. `studio.py build`, `build-audio.py`, `src/pipeline/tts.py`, `frame-review.py`, `visual-director.py render`, `studio.py captions --timing words`, `studio.py script --probe`, `anatomy3d-bench.py`, `rig3d-stills.py`, `rig3d-seek.py`, `fitness.py sheets`, `frame-rate.py analyse|convert`, `reference-corpus.py doctor|analyze|strip|listen`, and the render stage of `build-project.sh`/`render.sh` all acquire this host lock automatically (re-entrant under a parent holder). Parallel sessions use `session-guard.py session-start <slug>` (one git worktree per film). Parallel work helps authoring and validation, not rendering.

Only raw ad-hoc `hyperframes` or headless Chrome invocations executed outside those wrappers bypass the lock. Each film's `src/index.html` is a single file, so two authors cannot edit different scenes of one film without merging.

## 10. Cost and resource considerations

No paid API is called by the pipeline (Verified by grep). `src/pipeline/assets/providers/kie.py` is an opt-in paid-asset adapter, tested only against a local stub, key read from the environment. Cost is local compute and disk.

Measured baseline (Observed 2026-11-02 in `docs/architecture-audit.md`): a 14 s 720p30 render took 22 s wall with a 686 MB peak across the render process tree; prior notes put Kokoro at ~1.4 GB and a 45–50 s build at 620–830 MB. Per-stage wall times and max RSS append to `logs/build-timings.jsonl`.

Disk (Observed 2026-12-01): repo workspace `11 GB` (`tools/` `5.6 GB`, `projects/` `2.4 GB`, `.venv` `1.3 GB`, `out/` `867 MB`, `.git` `169 MB`), plus `954 MB` in `~/.cache/hyperframes`. No automated cleanup policy exists for archives or caches.

## 11. Quality assurance mechanisms

| Layer | Mechanism | State |
|---|---|---|
| Static | `studio.py validate`: schemas, cross-references, determinism lint, runtime integrity, style/device/direction checks | Works, ~0.1–0.25 s |
| Pre-render script & direction | `studio.py script [--probe]`, `studio.py direction`, `studio.py hook score` | Works |
| Preview | `frame-review.py` (clipped text, safe area, contrast, dead stretches, contact sheets) | Works (`.venv` Playwright installed) |
| Measured | `motion-qa.py` (objective / measured / judgment; never a quality verdict) | Works |
| Technical | `run-qa-gates.sh`: streams, EBU R128, black gaps, bitrate, Earshot; `--expect-width/height/fps/duration/lufs` | Works |
| Creative & editorial | `qa/creative-review.json` (17 criteria for new films, 12 for older reviews; pass if all ≥ 3 and mean ≥ 3.5); `media-critic` cluster + `motion-graphics-learning` (`docs/motion-graphics-principles.md`) | Works; judgment is the reviewer's |
| Tests | 15 passing suites + `test-studio-runtime.py` (11/11 Playwright OK) | `test-studio.py`, `test-audio-stack.py`, `test-rig3d.py` currently have failures (section 12 & 18) |

Missing: automated audio/picture sync check, factual verification of narration, CI. Scene repetition is detected from storyboard metadata (`studio.py direction`, `src/pipeline/direction.py`), with a frame-hash helper; it is a lead for a reviewer, not a verdict.

## 12. Known limitations

- `test-audio-stack.py`: Suites 1–3 pass (Openverse, `earshot 1.0.0`, `real-sfx` moment extraction/mix/critique), but Suite 4 fails because `run-qa-gates.sh` prints `[Gate 1/5]` instead of `[Gate 1/4]` and the test checks flat `out/btree-database-indexing.mp4` instead of `out/technology/btree-database-indexing/btree-database-indexing.mp4`.
- `test-studio.py`: currently fails (5 failures, 23 errors, 1 skipped) because `CHAI` points at `masala-chai/v1-recipe` (which lacks `index.html`/`project.json`) and review tests reflect 12 vs 17 criteria.
- `test-rig3d.py`: 24 of 27 pass, 3 failures observed (`test-anatomy3d.py` not re-run in this check).
- `workspace-governance.py` passes all 7 gates with 1 warning: `scripts/build-catalogue.py` is not registered in `catalogue/data/tools/`.
- `ruff` and `pytest` are not installed in `.venv`, so `ruff check` did not run.
- Blender `5.2.4` is not installed on this Mac yet (`visual-director.py doctor`), so Blender plates and `mythic3d.py` remain untested on this host.
- All 15 style systems, 9 style templates, and most effects/techniques are `experimental`; promotion requires render-host evidence.
- No real 5–12 minute `long` film has been rendered end-to-end yet (`docs/video-forms.md`).
- Google Fonts in legacy compositions or `frame-review.py --fonts google` still hit the network when used (bundled fonts + vendored GSAP/Three.js work offline).

## 13. Scalability assessment

| Dimension | Assessment |
|---|---|
| More projects | File-based and cheap; storage grows linearly and `out/` duplicates every render |
| Longer videos | Worked up to 112.5 s (`type-a-url-landscape.mp4`) and 104.5 s (`bhopal-gas-tragedy`); segmented render tested on a 22 s fixture; 5–12 min `long` film unrendered |
| 1080p / 60 fps / 4K | Defined in presets, **untested** here |
| More complex animation | Not measured; render time is accepted by policy, memory is bounded by one worker |
| More workers | Not supported by design (8 GB) |
| More styles / categories | Easy for categories (JSON); styles touch a record, a CSS file and tags; "what is a style" is an open decision in `TODO.md` |

## 14. Weighted architecture scorecard (2026-11-02 baseline)

Scores below reflect the `2026-11-02` baseline audit in [docs/architecture-audit.md](docs/architecture-audit.md) (**5.95 / 10** after that audit's fixes, **5.77** as found; not re-scored in this 2026-12-01 doc sync).

| Rubric | Score | Weight | Confidence | Key finding (2026-11-02 audit) |
|---|---:|---:|---|---|
| A Cost efficiency | 7 | 10% | Medium | No paid calls; agent-session token cost unknown |
| B Execution efficiency | 6 | 10% | Medium | 1.6× real time on a light fixture; serial by design |
| C Concurrent development | 5 | 10% | Medium | Unified `heavy` host lock across worktrees added in Nov 5 follow-up |
| D Visual diversity | 6 | 10% | Medium | Style systems expanded to 15 + 9 style templates; all remain experimental |
| E Scalability | 5 | 12% | Low | Segmented render added for >180 s; 5–12 min film & higher resolutions untested |
| F Modularity | 6 | 8% | Medium | Good schemas and boundaries; `studio.py` monolith, hard-wired renderer |
| G Maintainability | 6 | 8% | Medium | Strong tests and docs; lint tooling (`ruff`/`pytest`) still absent from `.venv` |
| H Reliability | 6 | 8% | Medium | Stage-fail-stop, render stamps, partial renders, narration currency |
| I Quality assurance | 7 | 10% | High | Playwright preview works now; direction QA, critic cluster & principles added |
| J Resource management | 7 | 5% | Medium | Serial locks, 686 MB measured render peak; no cleanup policy |
| K Extensibility | 6 | 5% | Medium | Formats, categories, style templates & Blender plate kit modular |
| L Reproducibility | 4 | 4% | High | Creative tooling committed & GSAP/Three.js vendored; no Python lockfile |
| **Weighted total** | **5.95** | 100% | | Historical 2026-11-02 baseline |

## 15. Top architectural risks

1. **No pinned Python lockfile** (High): `.venv` and Homebrew `python3.12` split ML/TTS packages (`kokoro`, `misaki` outside `.venv`; `ruff`, `pytest` missing).
2. **Test drift on refactored layouts/rubrics** (High): `test-studio.py`, `test-audio-stack.py`, and `test-rig3d.py` currently show failures against updated paths/criteria.
3. **Unproven scale & external engines on M2** (Medium): Blender `5.2.4` is not installed/benchmarked on M2 yet, and no 5–12 min `long` film has been built end-to-end.
4. **Experimental status across styles & kits** (Medium): all 15 styles, 9 style templates, 3D fitness kit, mythic kit, and runtime `1.19.0` features need render-host sign-off.
5. **Disk growth with no cleanup policy** (Low): workspace is 11 GB (`tools/` 5.6 GB, `projects/` 2.4 GB, `out/` 867 MB) plus 954 MB `~/.cache/hyperframes`.

## 16. Improvements implemented since 2026-11-02

- **Concurrency & reliability:** unified `heavy` host lock (`session-guard.py` + `hostlock.py`) shared across worktrees and all heavy scripts; render stamps (`visuals.stamp.json`), `.partial.mp4` promotion, narration currency checks, `aresample=48000` after `loudnorm`, `logs/build-timings.jsonl`.
- **Offline assets & fonts:** GSAP `3.12.5` and Three.js `r158` vendored in `src/studio/vendor/`; Playwright installed in `.venv` (`frame-review.py` and `test-studio-runtime.py` runnable locally).
- **Repo hygiene & category grouping:** creative-intelligence tooling committed; `git holds the tool only` policy in `.gitignore` (`projects/`, `series/`, `out/`, `prompts/` ignored); `src/pipeline/projects.py` groups `projects/<category>/<slug>/` and `out/<category>/`.
- **Upgrades & archive safety:** `studio.py upgrade --all` bumps runtime to `1.19.0`, re-syncs `_studio/`, regenerates entry files, and archives superseded renders (`renders/history/` & `out/<category>/archive/`).

## 17. Recommended future improvements

In priority order: update `test-studio.py`, `test-audio-stack.py`, and fix the 3 `test-rig3d.py` failures; add a pinned requirements/lockfile and `studio.py doctor`; register `scripts/build-catalogue.py` in `catalogue/data/tools/`; install and benchmark Blender `5.2.4` on M2; render a 5–12 min `long` pilot film and review experimental styles/templates for promotion; add an automated audio/picture sync check and CI.

## 18. Validation results (Observed 2026-12-01, Mac M2)

| Check | Result |
|---|---|
| `test-studio-runtime` (Playwright Chromium) | **11 / 11 OK** (13.1 s) |
| Pure-Python & CLI suites (`video-forms` 17, `short-form` 74, `explanation-devices` 14, `direction` 18, `style-templates` 35, `motion-catalogue` 16, `motion-primitives` 8, `workspace-governance` 15, `creative-intelligence` 61, `fitness` 34, `mythic` 7, `reference-corpus` 29 [1 skipped], `frame-rate` 23, `visual-director` 22 [1 skipped], `mythic3d` 6 [4 skipped]) | **All OK** |
| `test-studio` (71 tests) | **FAIL** (5 failures, 23 errors, 1 skipped: `CHAI` points to `masala-chai/v1-recipe`, 12 vs 17 review criteria) |
| `test-audio-stack` | **FAIL** in Suite 4 (`[Gate 1/5]` vs `[Gate 1/4]` and flat `out/btree-database-indexing.mp4` path); Suites 1–3 pass |
| `test-rig3d` (27 tests) | **FAIL** (24 pass, 3 failures; `test-anatomy3d` not re-run in this check) |
| `motion-catalogue.py validate` | **PASS** (4 `mythic-tale` sample-checkout warnings) |
| `workspace-governance.py` (7 gates) | **PASS** (1 warning: `scripts/build-catalogue.py` unregistered in `catalogue/data/tools/`) |
| `ruff` | **Not run** (`ruff` not installed in `.venv`) |

## 19. Last verified date

2026-12-01 (host: Apple M2, 8 GB; HyperFrames `0.9.106`; FFmpeg `9.0.2`; Earshot `1.0.0`; Python `.venv` `3.12.16`; Studio runtime `1.19.0`). Baseline architecture audit: `2026-11-02` in [docs/architecture-audit.md](docs/architecture-audit.md).

## 20. Major capabilities added (Nov 2026)

- **Three video forms & long-form pipeline (2026-11-07/08):** `short`, `mid`, `long` (`specs/video-types.json`, `docs/video-forms.md`), storyboard `chapters`, `scripts/render-segments.py`, length-aware `frame-review.py`, looping `bgm`.
- **Posters, catalogue & Ideas sheet (2026-11-07):** `scripts/poster.py` (`poster.jpg` + `poster.json`), `scripts/build-catalogue.py` -> `out/catalogue.html` with topic-colored grid, progress tags, and editable Ideas workbook over `docs/project-ideas.md`.
- **Four-phase lifecycle, story-writer, style templates & captions (2026-11-06/07):** `.claude/agents/story-writer.md`, `qa/story-review.json`, 9 style templates (`docs/style-templates.md`, `studio.py style`), word-timed captions (`studio.py captions --timing words`, `studio.py words`, `docs/caption-design.md`, `caption-designer`).
- **Sinew fitness capability (2026-11-08–11-29):** `/fitness` skill, `body-lab` template, `sinew-lab` style, Cobalt Sculpt 2D Tibi (`2.3.0`, `rig_seat.py`, master `src/fitness/tibi/`), vendored Three.js 3D Tibi (`tibi3d` `0.9.0`, `anatomy3d` `1.6.0`, `exercises3d`, `stations.js`), `scripts/fitness.py` + `fitness-{animatic,qa,gates,publish,clip}.py`, `rig3d-{check,seek,stills}`, `anatomy3d-{check,bench}`. Demo: `projects/fitness/how-muscles-grow` (`docs/fitness-studio.md`).
- **Mythic tales (2026-11-23):** `/mythic-tales` & `mythic-figure-designer`, `mythic-tale` template, 4 light looks (`mythic-paper`, `shadow-lantern`, `painted-folio`, `carved-relief`), `Studio.kit.mythic` (`0.5.0`), `myth-sources.py`, `mythic3d.py` (`src/blender/mythic3d/`).
- **Visual engines & frame rate (2026-11-24):** `visual-director` subagent/skill & `scripts/visual-director.py` (HyperFrames + Three.js + experimental Blender `5.2.4` plates); `frame-rate` skill & `scripts/frame-rate.py` (native re-render & probed interpolation).
- **Explanation devices & Direction / Shot Grammar (2026-11-28/29):** `studio-explain.js` (`1.18.0`, `docs/explanation-devices.md`), `Studio.space.shot`/`hold`, transition presets, `Studio.comp.dataStory`, `specs/shot-grammar.json`, `specs/personalities.json`, `studio.py direction` (`1.19.0`, `docs/shot-grammar.md`, `docs/personality-and-hooks.md`).
- **Post-render critic cluster & principles learning (2026-11-30):** read-only `media-critic` orchestrating `video-critic`, `audio-critic`, `narration-critic`, plus `motion-graphics-learning` maintaining `docs/motion-graphics-principles.md` (`MGL-*`, separate from `docs/motion-graphics-technical-reference.md` `MGT-*`).

---

## Constraints worth repeating

- One render at a time. Always `--low-memory-mode` and `< /dev/null`. Never run concurrent HyperFrames, headless Chrome or Kokoro jobs.
- TTS only through `src/pipeline/tts.py` or `scripts/build-audio.py`.
- Never edit `src/_studio/`; edit `src/studio/` and run `studio.py sync`.
- Render duration is not a constraint; do not cut visual density to save time.
- Never commit secrets. Reference videos stay outside the repo; learn techniques, never assets. Reference-derived caches live in `reference/`, never in `out/`.

## Open-source credits

Motion Lab's own code, scripts, skills and docs are MIT licensed.

| Tool | Maintainer | License |
|---|---|---|
| [Kokoro TTS](https://huggingface.co/hexgrad/Kokoro-82M), [Misaki](https://github.com/hexgrad/misaki) | hexgrad | Apache-2.0 |
| [eSpeak NG](https://github.com/espeak-ng/espeak-ng) | eSpeak NG Team | GPLv3 |
| [HyperFrames](https://hyperframes.dev) | HyperFrames Team | MIT / CLI |
| [GSAP 3](https://gsap.com) | GreenSock / Webflow | GreenSock Standard "No-Charge" |
| [Earshot](https://github.com/Leonxlnx/earshot) | Leon (@Leonxlnx) | MIT |
| [Clipwing Skills](https://github.com/Clipwing/skills) | Clipwing Team | MIT |
| [Openverse](https://openverse.org) | WordPress Foundation | CC-licensed metadata (CC0 / CC BY assets, attribution logged) |
| [FFmpeg](https://ffmpeg.org) | FFmpeg Developers | LGPLv2.1+ / GPLv2+ |
| [Three.js](https://threejs.org), [Anime.js](https://animejs.com) | mrdoob & contributors, Julian Garnier | MIT (`Three.js` r158 vendored; `Anime.js` blocked) |
| [Blender](https://www.blender.org) | Blender Foundation | GPL-2.0-or-later (optional external `5.2.4 LTS` plate renderer, not installed on this Mac) |
| [Playwright](https://playwright.dev) | Microsoft | Apache-2.0 (installed in `.venv`) |
| SoundFile, SciPy, NumPy | their developers | BSD-3-Clause |
| jsonschema | Julian Berman | MIT |
