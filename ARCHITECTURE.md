# Motion Graphics Production Pipeline: System Architecture

> **Repository:** this workspace (paths below are repository-relative)  
> **Render hosts:** Apple Silicon macOS (**8 GB** `apple-silicon-8gb` and **16 GB** `apple-silicon-16gb` baselines in `specs/host-profiles.json`) with HyperFrames, FFmpeg, VoiceStudio (`mlx-audio`: Kokoro-82M / VoxCPM2-8bit) + local Kokoro fallback, and optional Blender `5.2.4 LTS`  
> **Outputs:** short, mid, and long motion pieces in 16:9 (1280×720), 9:16 (720×1280) and 1:1 (1080×1080) at 30 fps (24/25/60 allowed), light themes by default. Legacy technical explainers stay 1280×720 single-format.

Section 0 describes the general-purpose creative studio. Sections 1–7 describe the original technical-explainer pipeline, which still runs unchanged for projects without `project.json`.

---

## 0. Creative Studio Architecture

<a id="lifecycle"></a>

### 0.1 Lifecycle

Each studio project lives in `projects/<module>/series-<slug>/<project>/`, `projects/<module>/<project>/`, or `projects/<category>/<slug>/` (`src/pipeline/projects.py` resolves module+series, module-standalone, category-grouped, flat, and legacy versioned paths; per `.gitignore`, active `projects/`, `out/`, and `assets/audio/` are tracked in git while `projects/**/renders/history/`, `out/**/archive/`, `out/storytelling/`, legacy `series/`, `prompts/`, `logs/`, and `reference/` caches remain gitignored) and is driven by `scripts/studio.py`. A stage that does not apply is switched off in `brief.json`; it is never skipped silently.

The stages fall into four phases. Each phase ends at a gate, and a later phase sends a problem back to the phase that owns it:

1. **Brief and research.** The brief sets categories (`specs/categories.json`, 9 categories), the form (`short` 20–60 s, `mid` 60–180 s or `long` 5–12 min, each ±15 s; `specs/video-types.json`, `docs/video-forms.md`), which fixes the allowed platforms and formats (portrait for short, either for mid, landscape for long, or portrait for long when the brief asks) and the length window, and the style template (`catalogue/data/style-templates/`, 9 templates). Short-form prefers 45 s, up to 60 s for a complicated topic; long-form is told in storyboard `chapters` and rendered in checkpointed segments (`scripts/render-segments.py`). Research supplies facts only. *Gate:* `validate-research.py`.
2. **Story and structure.** The `story-writer` subagent owns the story (arc, beat map, hook, explanation `device`, `shot` grammar, `visual_hook`, `why`, narration script) and loops with research until it signs off. `creative-director` then settles the look on the anchor beat. *Gate:* `qa/story-review.json` verdict `complete`, checked by `studio.py validate`.
3. **Audio, visuals and sound, as one loop.** The steps run in order within each pass: measured speech (and word times via `studio.py captions --timing words`), then visuals snapped to spoken words (`studio.py words`, `Studio.cues.fromWords`) and routed per engine (`visual-director`), then sound from the animation moments. They are not parallel, because visuals are timed to measured audio and TTS, Whisper, Blender plates and frame review share the host lock. A timing or word change re-runs only the scenes it touches. *Gate:* pre-render review (`validate`, `studio.py script`, `studio.py direction`, `frame-review.py`, `motion-qa.py composition`).
4. **Render and review.** Stale Blender plates (if any), render, mux, the five technical gates, delivery to `out/<category>/<slug>-<format>.mp4` (+ publishing `cover` still), the poster (`poster.jpg`, the last non-black frame of the finished film, made by `build` itself; `scripts/poster.py`), then the creative review (`studio.py review`) and optional read-only critic-cluster review (`media-critic`). Failures route back to phase 2 (story) or 3 (picture and sound); recurring ones become rules (style template, story-writer rulebook, `docs/motion-graphics-principles.md` via `motion-graphics-learning`, or `docs/motion-graphics-technical-reference.md` for repo/runtime caveats) through the story-writer `retro`.

| Phase | Stage | Artefact | Tools and skills | When |
| --- | --- | --- | --- | --- |
| 1 | <a id="s0"></a>0 Brief and creative direction | `brief.json` (`specs/brief-spec.json`): objective, audience, subject categories (`specs/categories.json`, 9 categories), `voice.personality` (`specs/personalities.json`), platforms, formats, duration range, tone, 1–3 distinct directions, the selected one and why; style template pinned in `project.json` | `motion-graphics-designer`, `studio.py style` | always |
| 1 | <a id="s0r"></a>0R Research | `research.json` + `research.md` (or `research/dossier.json` for fitness): facts, ranges, disputes; answers to the story-writer's requests (no scene plan) | `technical-researcher`, `scripts/validate-research.py` (`fitness.py dossier`) | only when `brief.research.required` (factual topics) |
| 2 | <a id="s1"></a>1 Storyboard and style | `beatmap.json`, `storyboard.json` (`specs/storyboard-spec.json`, incl. `device`, `shot`, `mechanism`, `visual_hook`), `qa/story-review.json`; design profile from the bake-off | `story-writer` (story, beats, sign-off), `creative-director` (look), `motion-library-guide` | standard/complex briefs, or when the template requires it |
| 2 | <a id="s2"></a>2 Script | `src/narration.json` | `story-writer` (words), `voice-director` (authoritative preset/device config from `specs/voice-presets.json`, respellings, voice, speed), `voice-studio-use`, `kokoro-smart-tts-skill` (fallback) | only with narration |
| 3 | <a id="s3"></a>3 Speech and timing | `audio/*.wav`, `audio/timeline.json`, `audio/words.json` | `scripts/build-audio.py` → `src/pipeline/narration.py` + `voicestudio.py` (8 GB `kokoro`, 16 GB `voxcpm2`) or `tts.py` Kokoro fallback; `studio.py captions --timing words`, `studio.py words` (`specs/caption-presets.json`, `src/pipeline/caption_style.py`, `docs/caption-design.md`) | only with narration |
| 3 | <a id="s4"></a>4 Composition | `src/index.html` on the vendored runtime `src/_studio/`, optional `visual-plan.json` + `src/plates/` | `visual-director`, `motion-graphics-designer`, `gsap-*`, `kinetic-typography` | always |
| 3 | <a id="s4b"></a>4B Sound design | `audio/sfx-track.wav`, optional `audio/bgm.wav` | `real-sfx`, `bg-music`, `earshot` | optional |
| 3 | <a id="s7"></a>7 External footage | `assets/generated/` | `scripts/ingest-asset.sh` | optional |
| 3 | <a id="s5"></a>5 Validate and lint (pre-render gate) | `qa/frame-review/`, `qa/motion/` | `studio.py validate`, `studio.py script`, `studio.py direction`, `scripts/frame-review.py`, `motion-qa.py composition`, `visual-director.py check`; `hyperframes lint` (render host) | always |
| 4 | <a id="s6"></a>6 Render per format | `renders/<format>/visuals.mp4` | `hyperframes render --composition index.<format>.html` (`--low-memory-mode` on 8 GB host; auto-workers on 16 GB host via `specs/host-profiles.json`; or `scripts/render-segments.py` >180 s) | render host |
| 4 | <a id="s8"></a>8 Assembly | `renders/<format>/final.mp4` → `out/<category>/<slug>-<format>.mp4` (+ `-cover.png`, `poster.jpg`) | `studio.py build` (FFmpeg `amix` + `loudnorm` + 48 kHz resample), `scripts/poster.py` | render host |
| 4 | <a id="s9"></a>9 QA and review | technical gates, `qa/creative-review.json` (17 criteria), optional `qa/media-review/media-review.{md,json}`, `docs/motion-graphics-principles.md`, `docs/motion-graphics-technical-reference.md`, story-writer retro (`.claude/skills/story-writer/references/lessons.md`) | `run-qa-gates.sh`, `studio.py review`, `media-critic` cluster, `motion-graphics-learning`, `story-writer` | always |

```bash
python scripts/studio.py new <slug> --template illustrated-explainer --type short --category technology [--style editorial-light]
# phase 1: brief.json (+ research) -> phase 2: story-writer sign-off -> phase 3: audio, captions, src/index.html, sound
python scripts/studio.py validate <slug>
python scripts/frame-review.py <slug> --fonts google      # Playwright contact sheets in qa/frame-review/
python scripts/studio.py build <slug> --dry-run          # prints the per-format plan anywhere
python scripts/studio.py build <slug>                    # render host: plates, render, mux, QA, cover, poster
python scripts/studio.py review <slug> --init            # then score qa/creative-review.json
```

<a id="capability-model"></a>

### 0.2 Capability Model

| Layer | Catalogue folder | Examples | Implementation |
| --- | --- | --- | --- |
| Libraries | `catalogue/data/libraries/` (10) | `gsap` (vendored 3.12.5), `threejs` (vendored r158), `html-css-native`, `lottie-web`, `p5-brush` | `src/studio/vendor/` or browser-native |
| Primitives | `catalogue/data/primitives/` (25) | `split-text`, `svg-path`, `seeded-particles` | `src/studio/*.js`, `*.css` |
| Effects and recipes | `catalogue/data/effects/` (68), `recipes/` (60) | `text-mask-rise` / `line-mask-rise`, `liquid-transition` / `liquid-rise`, camera/transition presets | runtime APIs in `src/studio/` |
| Compositions | `catalogue/data/compositions/` (30) | `title-card`, `item-list`, `step-header`, `end-card`, `caption-band`, explanation devices | `src/studio/studio-compositions.js`, `studio-film.js`, `studio-explain.js` |
| Style systems | `catalogue/data/styles/` (15) | `editorial-light` (default), `paper-cut`, `swiss-minimal`, `sinew-lab`, `mythic-paper`, `shadow-lantern`, `painted-folio`, `carved-relief`, `cinematic-dark`, `dark-tech` | `src/studio/styles/*.css` |
| Style templates | `catalogue/data/style-templates/` (9) | `systems-blueprint`, `proof-canvas`, `data-ledger`, `chronicle`, `storybook`, `news-brief`, `science-atlas`, `body-lab`, `mythic-tale` | JSON contracts (`docs/style-templates.md`, `studio.py style`) |
| Design profiles | `catalogue/data/design-profiles/` (24) | 10 registry profiles + 14 reference-extracted profiles | measured/prescribed design DNA (`design-dna.py`) |
| Project templates | `catalogue/data/project-templates/` (10; 3 active on disk) | `illustrated-explainer`, `fitness-explainer`, `mythic-film` (7 others `proposed`) | `templates/projects/<id>/` |
| Techniques | `catalogue/data/references/` (96) | `pen-led-stroke`, `element-bloom-transition`, `rendered-3d-objects` | runtime APIs named in each record, or a documented capability gap |
| Reference sources | `catalogue/data/reference-sources/` (64) | `ref-92c22222a2` (one record per reference video) | evidence only; the videos stay outside the repository ([0.8](#reference-corpus)) |

The catalogue also tracks governance collections (`skills/` 56, `tools/` 46, `agents/` 6, `integrations/` 7, `shared/` 17 — 16 collections total). Technique records (`catalogue/data/references/`) describe a visual or motion technique: purpose, behaviour, mechanics, parameters, use cases, failure modes, a capability class, provenance (which inspected references show it, and when) and validation evidence. Their lifecycle is derived, not declared: observed → specified → prototyped → tested (preview or render evidence) → approved (render-host evidence only). Status flows proposed → experimental → approved; `motion-catalogue.py validate` rejects dependencies on less mature components. New components start as experimental and are promoted only after a HyperFrames render on the render host. Search across all layers with `python scripts/motion-catalogue.py search "<intent>" --type effect|recipe|primitive|composition|template|style|style-template|profile|technique|source`; `recommend --brief projects/<slug>/brief.json` ranks techniques, precedents and styles for a brief.

<a id="runtime"></a>

### 0.3 Studio Runtime

`src/studio/` is canonical (`Studio.version = '1.19.1'`): `studio-core.js` (format, safe area, seeded randomness, timeline registration, scene switches), `studio-draw.js`, `studio-type.js`, `studio-motion.js` (including `Studio.space.shot`/`hold` and transition presets), `studio-compositions.js`, `studio-rig.js`, `studio-film.js`, `studio-explain.js` (explanation devices), `studio-base.css`, `styles/` (15 style sheets), `kits/fitness/` (13 files), `kits/mythic/` (4 files), and `vendor/` (`gsap.min.js` 3.12.5, `three.min.js` r158). HyperFrames serves only the project folder, so `studio.py sync` copies all 43 runtime files into `projects/<category>/<slug>/src/_studio/` with `studio.lock.json` (SHA-256 per file). Local edits there are rejected: change `src/studio/` and re-sync. `studio.py upgrade <slug>... | --all` applies a runtime or preset upgrade to projects (sync, then `formats`) and moves every render it supersedes to `renders/history/<format>/<when>/` with a `history.json` (reason, old render time, changed `src/` files); the delivered copy moves to `out/<category>/archive/<slug>-<format>.<when>.mp4` (or `out/archive/` if uncategorized). `build` does the same for any stale render before re-rendering it, and stamps record their per-file inputs so a later archive can name what changed. Upgrades are never held back because earlier videos would go stale. Versions under `archive/` stay as built: governance still rejects edits to their vendored runtime but no longer asks their entry files to follow later presets.

Determinism rules (linted by `studio.py validate`): one paused GSAP timeline registered last through `Studio.build`; no `Math.random`, wall-clock time, timers, `requestAnimationFrame` or infinite repeats; entrances use `fromTo` with `immediateRender`; scene visibility switches 1 ms after the cue so backward seeks restore state; fonts are HyperFrames-bundled families or declared with `@font-face`. Self-test: `tests/test-studio-runtime.py`.

<a id="formats"></a>

### 0.4 Formats and Layout

`specs/format-presets.json` defines landscape 16:9 (1280×720 default, 1080p, 4K), portrait 9:16 (720×1280 default with `safe_area.bottom = 0.234`, 1080×1920), square 1:1 (1080×1080), frame rates 24/25/30/60, safe areas per format and the text floor (2.6 % of the short side). Authors write one `src/index.html` for the primary format; `studio.py formats` writes `src/index.<format>.html` with the root size and CSS variables (`--w`, `--h`, `--u` = 1 % of the short side, `--safe-*`). Layout adapts through `#root[data-format=…]` rules and `Studio.pick({landscape, portrait, square})`, so each format is composed rather than cropped. HyperFrames cannot change aspect ratio at render time, hence one entry file per format. Projects live in `projects/<category>/<slug>/` (active files tracked in git; `renders/history/` gitignored), and `studio.py validate` and `workspace-governance.py` Gate 7 fail when generated `src/index.<format>.html` files are missing or stale.

<a id="video-spec"></a>

### 0.5 Project Configuration

`project.json` (`specs/video-spec.json`, v2) holds the template, style system, optional `style_template: {id, version}`, formats (primary and optional safe-area overrides), fps, duration, quality, timing source (narration, music or fixed), audio (narration on or off, `voice_preset` from `specs/voice-presets.json`, voice, speed, `prosody` [`raw` default or `smart`], `prosody_preset`, licensed music, SFX, captions, `caption_preset`, loudness target) and runtime version. `src/pipeline/projects.py` resolves both category-grouped (`projects/<category>/<slug>/`) and flat (`projects/<slug>/`) layouts. Projects without `project.json` are legacy explainers: `studio.py build` delegates them to `scripts/build-project.sh`, and `build-project.sh` hands studio projects to `studio.py build`.

### 0.6 Quality Assurance

- **Technical:** `run-qa-gates.sh` (streams, loudness, black gaps, container, Earshot). `studio.py build` passes `--expect-width/--expect-height/--expect-fps/--expect-duration`, `--expect-lufs` when audio exists, or `--allow-silent`; mismatches exit 2. Without flags the script stays informational for legacy builds.
- **Preview:** `scripts/frame-review.py` seeks every format in headless Chromium (via `.venv` Playwright) and flags clipped or overlapping text, text below the floor, safe-area violations, estimated low contrast, dead stretches, blank frames and unread lines. It writes contact sheets (`contact-matrix.png`) and `report.json` to `qa/frame-review/`.
- **Pre-render & Motion QA:** `studio.py validate` (schemas, determinism, `style check`, `devices`, `direction`), `studio.py script [--probe]` (timed sentence sheet, hook/rhythm/loop, `named_things`, film-time gap audit from `qa/motion/tweens.json`), `studio.py direction` (shot/camera/transition repetition, hook directions, ending), and `scripts/motion-qa.py` (objective / measured / judgment findings).
- **Creative:** `qa/creative-review.json` scores **17 criteria** for new films (the original 12 plus 5 direction criteria: `hook_and_personality`, `composition_variety`, `camera_and_transitions`, `mechanism_shown`, `ending_and_share`; older reviews keep 12) from 1 to 5 with evidence; it passes when every score is at least 3 and the mean is at least 3.5. Automated checks do not replace looking at frames.
- **Post-render critic cluster & learning:** `media-critic` orchestrates read-only specialist reviews (`video-critic`, `audio-critic`, `narration-critic`) into `qa/media-review/media-review.{md,json}`; `motion-graphics-learning` distills recurring craft/narrative lessons into `docs/motion-graphics-principles.md` (`MGL-*`), separate from the repo/runtime operational reference `docs/motion-graphics-technical-reference.md` (`MGT-*`).

<a id="verification-status"></a>

### 0.7 Verification Status (2026-12-01, Mac M2 render host)

| Item | Where | Result |
| --- | --- | --- |
| Studio runtime self-tests (`tests/test-studio-runtime.py`) | Mac M2, `.venv` Playwright Chromium | 11 tests pass (13.1 s); covers core, reference, film helpers, backlog techniques, deep seat, explanation devices, shot grammar (`1.19.0`), fitness template layout, and word-cue parity |
| Pure-Python & CLI suites (`video-forms`, `short-form`, `explanation-devices`, `direction`, `style-templates`, `motion-catalogue`, `motion-primitives`, `workspace-governance`, `creative-intelligence`, `fitness`, `mythic`, `reference-corpus`, `frame-rate`, `visual-director`, `mythic3d`) | Mac M2 (`.venv/bin/python`) | Pass (`video-forms` 17, `short-form` 74, `explanation-devices` 14, `direction` 18, `style-templates` 35, `motion-catalogue` 16, `motion-primitives` 8, `workspace-governance` 15, `creative-intelligence` 61, `fitness` 34, `mythic` 7, `reference-corpus` 29 [1 skipped], `frame-rate` 23, `visual-director` 22 [1 skipped], `mythic3d` 6 [4 skipped]) |
| Catalogue validation and governance gates (`motion-catalogue.py validate`, `workspace-governance.py`) | Mac M2 | Catalogue PASS (4 `mythic-tale` sample-checkout warnings); Governance 7/7 gates PASS (1 warning: `scripts/build-catalogue.py` unregistered in `catalogue/data/tools/`) |
| `tests/test-studio.py` | Mac M2 | 71 tests run: 5 failures, 23 errors, 1 skipped (`CHAI` points at `masala-chai/v1-recipe`, which has no `index.html`/`project.json`, and review tests assume 12 vs 17 criteria) |
| `tests/test-audio-stack.py` | Mac M2 | Suites 1–3 pass (Openverse, `earshot 1.0.0`, `real-sfx`: 20 moments, 19 cues, mix & critique); Suite 4 fails (`[Gate 1/5]` vs `[Gate 1/4]` label check and flat `out/btree-database-indexing.mp4` path) |
| `tests/test-rig3d.py` | Mac M2 | 27 tests run: 24 pass, 3 failures (`test-anatomy3d.py` not re-run in this audit) |
| Render toolchain (`hyperframes` `0.9.106`, `ffmpeg` `9.0.2`, `kokoro` `0.9.4` in `python3.12`, `earshot` `1.0.0`, `whisper-cli`) | Mac M2 | Installed and active; current studio deliverables in `out/technology/` (`how-cdns-make-internet-faster-portrait.mp4`, `type-a-url-landscape.mp4`); Blender `5.2.4` not installed (`visual-director.py doctor`); `ruff` and `pytest` not in `.venv` |
| Historical baseline (`2026-11-02` / `2026-10-30`) | `docs/architecture-audit.md` | Preserved for baseline measurements and earlier Windows-host verification history |

<a id="host-profiles"></a>

#### Host Profiles

Both **8 GB** (`apple-silicon-8gb`) and **16 GB** (`apple-silicon-16gb`) Apple Silicon M2 hosts are supported from one specification (`specs/host-profiles.json`) and stdlib detector (`src/pipeline/hostprofile.py`):

- **Selection:** `sysctl hw.memsize <= 12 GB` (or `MOTION_LAB_HOST_PROFILE=8gb`) selects `apple-silicon-8gb` (`--low-memory-mode`, `1.5 GB` reserve); `> 12 GB` (or `MOTION_LAB_HOST_PROFILE=16gb`) selects `apple-silicon-16gb` (HyperFrames RAM auto-workers, `2.0 GB` reserve). Both profiles stay serialized behind the single `heavy` lock (`session-guard.py` + `src/pipeline/hostlock.py`), and compositions must still stay within the 8 GB portability floor (`<= 1.5 GB` per-worker footprint, `<= 1M` polys in default Blender scenes, segmented builds above `180 s`).
- **Diagnostics:** `python scripts/studio.py doctor [--json] [--strict]` inspects active host profile, RAM/disk headroom, Python environments (`.venv` + `python3.12`), system tools, browser caches, Earshot, and Blender.
- **16 GB M2 setup & measured baseline (2026-12-04, macOS 15.4.1, 8 cores):** `hyperframes 0.10.15`, `ffmpeg 9.1`, `whisper.cpp 1.9.6`, `espeak-ng 1.52.0`, `kokoro 0.9.4` (`.venv` + `python3.12`), `earshot 1.0.0`, `uisfx`, and `Blender 5.2.4 LTS`. `motion-quality-v1-baseline` (14 s 720p30): `9.76 s` / `853.8 MB` (`--low-memory-mode`) vs `9.31 s` / `1,741.0 MB` (auto); `how-cdns-make-internet-faster` (45.4 s 720x1280): `26.73 s` / `1,296.1 MB` vs `24.14 s` / `2,407.8 MB`; `how-muscles-grow` (10 s Three.js 720p30): `19.93 s` / `1,564.1 MB` vs `14.90 s` / `2,849.0 MB`; Kokoro warm (169 chars): `9.45 s` / `1,726.7 MB` raw, `10.20 s` / `1,618.9 MB` smart; Blender `5.2.4` `hero-orbit` (720x1280, 15 frames): warm EEVEE `16.64 s` (`395.6 MB` RSS), Cycles Metal GPU `214.05 s` (`1,244.6 MB` RSS).

<a id="reference-corpus"></a>

### 0.8 Reference Corpus and Technique Knowledge Base

Reference videos teach techniques; they are never source material. `scripts/reference-corpus.py` and the `reference-analyst` skill turn a folder of user-supplied videos into reviewed, searchable knowledge that projects reuse.

| Layer | Location | Tracked | Written by |
| --- | --- | --- | --- |
| Videos | outside the repository, found through `--root DIR` or `MOTION_REFERENCE_ROOTS` | never | the user |
| Analysis cache: sampled frames, overview/scene/transition/motion sheets, audio panel, `signal.json` | `reference/analysis/<id>/` | never (third-party imagery, possibly brand marks) | `reference-corpus.py analyze` |
| Source record: file name, size, SHA-256, rights and brand assets, `media` and `automated` evidence, the analyst's notes | `catalogue/data/reference-sources/ref-<sha256[:10]>.json` (`reference-source.schema.json`) | yes | the tool writes `media` and `automated` only; the analyst writes `analysis`, `techniques`, `rights`, `categories` |
| Technique record | `catalogue/data/references/<id>.json` (`reference.schema.json`) | yes | the analyst |
| Implementation | runtime APIs in `src/studio/` plus effect, recipe and composition records | yes | development |
| Evidence | `tests/studio-runtime/{reference,backlog,explain,direction}-techniques.html`, `tests/reference-derived/<name>/`, demo projects, `benchmark.json`, `docs/reference-playbook.md` | yes (reports and contact sheets, not sampled frames) | tests, `frame-review.py`, `reference-corpus.py playbook`, `tests/reference-derived/benchmark.py` |

**Measurement versus judgement.** The tool measures: MP4 boxes parsed in pure Python (no ffprobe), content hash, cuts and soft transitions (coarse scan, frame-accurate refinement, a cut must be an isolated single-frame change), static holds, palette, motion windows, audio onsets, tempo and cut-to-onset/beat alignment against chance, plus `listen` (speech pace, loudness, and accents vs. cuts). The analyst judges: concept, typography, easing, motifs, techniques and rights, with observations kept apart from interpretations and a confidence per note. Re-running the tool never overwrites the analyst's blocks. Today the corpus holds 64 sources and 96 technique records (`docs/reference-playbook.md`).

**Capability classes** (`capability.support` on every technique): `native` (existing runtime and HyperFrames), `approximation` (a cheaper stand-in with stated limits, e.g. smear for motion blur), `additional-dependencies` (needs a tool outside the runtime, e.g. Blender pre-renders), `resource-constrained` (possible but too heavy for the 8 GB host as specified), `research-required` (no credible approach yet). `reference-corpus.py report --backlog` lists unsupported or unimplemented techniques by creative value, frequency and cost.

**Validation rules** (`motion-catalogue.py validate`): provenance may cite only inspected sources, with timestamps inside the video; source and technique links are two-way; preview or render validation needs evidence and an implementation; `approved` needs render-host evidence; measured resources need measurements; source IDs must match their hash; `inspiration-only` sources may not authorise brand assets. `studio.py validate` checks `brief.references[].technique_ids` and warns when a project leans on a technique that is only observed or specified.

**Adding a video.**

```bash
python scripts/reference-corpus.py ingest "<file-or-folder>"                 # hash, probe, create or alias records
python scripts/reference-corpus.py analyze --pending --root "<folder>"       # evidence into reference/analysis/<id>/
python scripts/reference-corpus.py listen --pending --root "<folder>"        # speech pace, loudness and accents vs cuts
# look at overview/scenes/transitions/motion/audio sheets, then write analysis + techniques (reference-analyst skill)
python scripts/reference-corpus.py check --name "<candidate technique>"      # extend an existing record when it is a duplicate
python scripts/motion-catalogue.py validate
python scripts/reference-corpus.py report --backlog
python scripts/reference-corpus.py playbook                                  # regenerate docs/reference-playbook.md
```

**Rights.** Every source defaults to `inspiration-only` with unknown licence. Logos, wordmarks, characters, product UI, footage and exact shot sequences are recorded as `brand_assets` with policy `exclude`; demos and projects reuse principles with original copy, drawing and choreography. Nothing from the cache or the videos may be committed or used as an asset.

**Cost.** `reference-corpus.py` runs under `hostlock` (`analysis` lock). Analysis runs at about 0.5x real time on the Windows dev host with the Edge decoder (one headless Edge, roughly 0.8 GB working set observed); the FFmpeg backend is implemented for headless hosts. On the M2, analyse one video at a time and never alongside a render or TTS.

### 0.9 Creative Intelligence Layer (optional, additive)

Planning, visual intelligence, asset acquisition and motion QA on top of the studio; every file is optional and a project without them behaves as before. Audit and design: `specs/creative-intelligence-architecture.md`; operation: `specs/creative-intelligence-guide.md`; what was built, tested and measured: `specs/creative-intelligence-report.md`.

| Layer | Artefact | Tool |
| --- | --- | --- |
| Narrative | `beatmap.json` (arc, beats, shots), `specs/narrative-arcs.json` | `scripts/beatmap.py` |
| Visual intelligence | design profiles (`catalogue/data/design-profiles/`, fact + basis: measured / inferred / subjective / prescribed / unknown), knowledge-base facets | `scripts/design-dna.py`, `src/pipeline/colorscience.py` |
| Style bake-off | `bakeoff/bakeoff.json`, `design-profile.json` | `scripts/bakeoff.py`, `src/pipeline/archetypes.py` |
| Assets | `assets/library/`, `<project>/src/assets/manifest.json` | `scripts/assets.py`, `src/pipeline/assets/` |
| Motion QA | `qa/motion/motion-qa.json` (objective / measured / judgment), critique pack; motion-variety and tween-conflict leads from the GSAP timeline | `scripts/motion-qa.py`, `scripts/dom-probe.mjs`, `scripts/tween-probe.mjs`, `src/pipeline/tweens.py` |
| Script, direction & captions | timed sentence sheet (speed-aware, stale-audio aware), hook score and clarity notes, storyboard `why` / `named_things` / `device` / `shot` checks; film-time gap audit from `qa/motion/tweens.json`; `audio/words.json` word times | `studio.py script [--probe]`, `studio.py direction`, `studio.py hook`, `studio.py captions --timing words`, `studio.py words`, `src/pipeline/{scriptlint,direction,hooks,devices,tweens,captions}.py`, `specs/{hook-formulas,explanation-devices,shot-grammar,personalities}.json` |
| Revision | spliced `renders/<format>/visuals.mp4` | `scripts/scene-revise.py` |

Skills and agents: `story-writer`, `creative-director`, `asset-engine`, `motion-director`, `caption-designer`. `studio.py validate` checks these files when present. Credentials come from environment variables only.

<a id="fitness"></a>

### 0.10 Sinew fitness capability (subject specialisation)

A subject specialisation of the studio, not a second pipeline. The `/fitness` skill (`.claude/skills/fitness/`) classifies a topic (`specs/fitness-spec.json` pillars and routing), scaffolds a `fitness-explainer` project (category `fitness`, style template `body-lab`, style `sinew-lab`, brand voice `sinew-coach`), and then runs the same four phases with two additions: an evidence-graded dossier (`research/dossier.json`, `scripts/fitness.py dossier`) in phase 1, and the Sinew rubric (`qa/fitness-review.json`, `scripts/fitness.py review`) in phase 4, where science, anatomy and biomechanics errors are critical.

| Layer | Location | Notes |
| --- | --- | --- |
| Rig engine | `src/studio/studio-rig.js` (runtime 1.4.0+) | generic: any character kit can use it |
| Fitness kit | `src/studio/kits/fitness/{anatomy,anatomy3d,brand,exercises,exercises3d,film3d,graphics,library,scenes3d,sculpt-data,sculpt,stations,tibi3d}.js` | 13 files synced with the runtime; `library.js` is generated from `assets/fitness/data/`, `sculpt-data.js` (`2.3.0`, incl. `rig_seat.py`) from the Cobalt Sculpt Tibi Python master `src/fitness/tibi/` (`fitness.py sculpt`) |
| Assets and provenance | `assets/fitness/manifest.json` (`specs/fitness-asset-spec.json`), `assets/fitness/sheets/` -> `previews/`, `brand/` | `fitness.py check` ties manifest, data and kit together (incl. 3D highlight-role audit) |
| QA & publishing | `scripts/fitness-{animatic,qa,gates,publish,clip}.py`, `rig3d-{check.js,seek.py,stills.py}`, `anatomy3d-{check.js,bench.py}` | pre-audio animatic, film QA diagnostics, human accuracy sign-off (`qa/fitness-signoff.json`), publishing metadata, frame-exact clipping |
| Sound identity | `.claude/skills/fitness/scripts/sinew_sound.py` | per-project `audio/generate_bed_and_sfx.py` calls it |

Temporal fitness regression: `scripts/rig3d-seek.py` uses the owned
`assets/fitness/lab3d/seek-bench.html` under the host lock to compare fresh and
revisited frames. Runtime 1.9.1 fixes skin/toe/mode state recovery, runs
`T3.bind` scene callbacks after camera preparation but before drawing, and
keeps split projection cameras childless. The public pose/callback signatures
are unchanged; pixel reads belong after the seek. This gate proves seek parity,
not anatomical accuracy (`docs/fitness-studio.md` section 7).

Historically, runtime 1.9.2 added opt-in `profileSampling: 'distance'` to Tibi/3D exercise
creation: core tubes honour unevenly spaced physical profile stations.
The legacy geometry remains the default pending the owner's look decision;
caches are separated by body and profile. The anatomy bench now defines a
240-cell diagnostic slice with image hashes and reviewed per-case verdicts;
the seek suite expands to 20 cases per profile. See
`docs/fitness-studio.md` section 8; neither suite grants human G3 approval.

Runtime 1.10.0 makes the integrated distance body the 3D development default
after the owner's full-body correction request. Profiled fans/bands, body-relative
centres, a deep upper-arm brachialis, figure-local morph normals, convex surface
colour mixing and a torso-owned top replace the exterior-looking forms.
The skin grid is 3.5 units; explicit legacy retains its old geometry/rendering.
Pose APIs, bone lengths, exercise timing and approved 2D art are unchanged.
Normal/clay region review and local gates supplement, not replace, human G3.
See `docs/fitness-studio.md` section 9.

The owner's shoulder follow-up rejected the remaining 1.10 knobs. Runtime
1.11.0 replaces the supporting joint orb/flat arm root with a sloping envelope
and rounded tapered deltoids, and exposes the figure's neutral stance through
`fig.defaultPose`. Authored-motion `T3.DEFAULT_POSE` values remain unchanged.
Same-pose geometry review, neutral clearance and actual defect controls are
separate checks; see `docs/fitness-studio.md` section 10.

Fitness skill 2.1 and Body Lab style template v2 onboard source-linked
communication lessons from a foreign reference videos web/still study, not its assets or
toolchain. The guide separates visible observations, publisher-reported process,
Sinew adaptations and unmeasured video/audio claims. It routes audience framing,
claim-to-drawing trace, matched comparisons, qualified progressions, rough
animatic review and original packaging into the existing authoring/review
workflow; numerical pacing rules and human accuracy gates are unchanged.
See `.claude/skills/fitness/references/foreign-reference-videos-study.md` and
`docs/fitness-studio.md` section 11. No fabricated video-corpus record or
automatic creative promotion is part of this onboarding.

Runtime 1.12.0–1.16.0 and 1.19.0–1.19.1 completed the remaining known-limit corrections and expanded the exercise libraries: flank/hip contour fixes (`anatomy` 1.3.0), camera fitting (`stage.fit`, `T3.fitScene`), fold/glute/cutaway/ponytail/arch/footRoll fixes (`anatomy` 1.4.0, `Tibi` 0.6.0), shoulder girdle bones and 18+ new 3D exercises across lower, push/pull and shoulder-girdle families (`anatomy` 1.6.0, `Tibi` 0.9.0, `sculpt` 2.2.0), `studio-film.js` + `kits/fitness/stations.js` with a reading-floor audit (`1.15.1`), the pose-driven side-view deep-flexion squat seat (`sculpt` 2.3.0, `src/fitness/tibi/rig_seat.py` in `1.19.0`), and Tibi 3D clean head (opt-in spark) plus a continuous lofted female ponytail mesh (`1.19.1`). See `docs/fitness-studio.md` sections 12–15 and `src/studio/studio-core.js` for details; human accuracy sign-off (`qa/fitness-signoff.json`) remains pending.

<a id="visual-engines"></a>

### 0.11 Visual engines and the visual director

HyperFrames (`0.9.106` on 8 GB M2, `0.10.15` on 16 GB M2) is the only compositor. Each storyboard scene is drawn natively in the page (HyperFrames SVG/DOM/Canvas, or Three.js inside it) or gets a **Blender plate**: an offline 3D render placed in the composition as a timed `<video>`. The `visual-director` skill and subagent decide per scene and record it in `projects/<...>/visual-plan.json` (`specs/visual-plan-spec.json`); engines, routing signals and the pinned Blender build (`5.2.4 LTS`, verified on Windows and on the 16 GB M2 Metal host; not yet tested on 8 GB M2) live in `specs/visual-engines.json`. Evaluation and evidence: `docs/visual-engines.md` (Remotion and Revideo stay blocked; Manim is proposed for equation morphing only).

| Engine | Status | Draws | Into the film |
| --- | --- | --- | --- |
| HyperFrames + GSAP + studio runtime | approved | type, 2D diagrams, charts, math as SVG, algorithms, UI, all text | itself |
| Three.js r158 (vendored) | experimental | stylised 3D, tracked 3D labels, the 3D Tibi | canvas in the page |
| Blender 5.2.4 LTS (headless `bpy`) | experimental | light transport, volumetrics, simulations, real lenses and camera moves | `src/plates/<id>.<format>.mp4` (opaque) or `.webm` (VP9 alpha) |

Flow: `visual-director.py plan <slug> --write` drafts decisions from the storyboard → the director decides, authors `blender/<id>.py` from `templates/blender/plates/` on the kit `src/blender/` (`mlab.py`: seconds, GSAP easing names, palette roles from the style sheet, short-side framing per format, seeded randomness) → `render --preview` contact sheets → the plate is placed in `src/index.html` → `studio.py validate` runs `check_plan` → `studio.py build` adds a `plates` stage before the HyperFrames render. Plates render once per format under the host render lock and carry a fingerprint (kit, script, job, Blender version) in `renders/plates/<id>/<format>/stamp.json`; a changed input re-renders the plate, and because plates live under `src/`, the film's own render stamp goes stale with them. `studio.py formats` rewrites `plates/<id>.<format>.<ext>` per entry file. No text is ever baked into a plate.

<a id="frame-rate"></a>

### 0.12 Frame rate: native re-render and measured interpolation

Going from 30 fps to 60 fps (or higher) fills every gap between two frames with a new picture. The `frame-rate` skill and `scripts/frame-rate.py` (logic in `src/pipeline/framerate.py`) choose where that picture comes from.

| Film | Path | Tool |
| --- | --- | --- |
| Studio project | **native**: `project.json` `fps: 60`, render again. HyperFrames samples the GSAP timeline at any rate, so every frame is real. The render fingerprint includes the fps, so old renders move to `renders/history/` on their own. | `frame-rate.py audit <slug> [--apply]`: 30 fps video layers (plates re-render at the project rate), authored moves that still strobe at the target rate (from `qa/motion/tweens.json` and the real GSAP ease slope), stepped motion (stays stepped), fps lookups, page motion blur (`data-motion-blur` on `#root`, kept by `rewrite_root`). |
| Any finished film without a re-renderable source | **convert**: one method per source frame pair. Holds, cuts and stepped cadence are copied. Dissolves are blended. Motion is blended, or motion-compensated (FFmpeg `minterpolate`) where a leave-one-out probe on the film itself shows MCI beating blend by 10%. | `analyse` (analysis lock) → `convert` (render lock; raw yuv420p pipes, audio copied, `.partial` then rename) → `verify` (frame count, duration, audio, distinct frames per second) → `sheet` (labelled strips to look at). |
| Above 60 fps | native 60, then convert 60 → 120 | Studio projects render at 24/25/30/60 (`specs/video-spec.json`). Platforms deliver at most 60. |

Outputs for a slug go to `renders/<fmt>/hfr/` and `qa/frame-rate/`. Nothing is copied to `out/` automatically. Status: experimental. It was calibrated on the Windows host (four films, a synthetic ground-truth scene; evidence in `.claude/skills/frame-rate/references/gap-filling.md`) and has not yet run on the M2.

---

### 0.13 Direction: shot grammar, personality, repetition QA (2026-11-29)

Audit finding: the pipeline made every scene move but nothing made scenes differ (lifting-faster-runner: one runner-left/card-right layout for six minutes). Reused: `Studio.space.camera/panTo/drift/sceneDrift/tour` (camera), `Studio.transition` and the `Studio.fx.*` effects (transitions), `hook-formulas.json` and the Truth/Pull/Clear gates (hooks), `CREATIVE_CRITERIA`, `motion-qa.py`, `explanation-devices` as the pattern for a spec-plus-checker. Added, not duplicated: a technique layer on the same camera state (`Studio.space.shot`, `hold`), six transition presets plus dispatch for the rest, `specs/shot-grammar.json` (techniques, archetypes, sizes, views, limits), `specs/personalities.json`, hook `mechanisms`, storyboard `shot`/`mechanism`/`visual_hook`, brief `voice`, story-review `hook.directions`/`personality`/`ending`, `src/pipeline/direction.py` (metadata repetition checks, a cheap frame-hash supplement, no model call), `studio.py direction`, five creative-review criteria for new films, and Tibi's deep-flexion seat (`rig_seat.py`, sculpt kit 2.3.0). Everything is experimental: runtime-tested in headless Chrome (`tests/studio-runtime/direction-techniques.html`, `sculpt-seat.html`), never rendered through HyperFrames. Limitations: repetition limits are first guesses; findings are leads; the camera shot log is not yet read from the browser by motion-qa; three-quarter view exists only in 3D.

### 0.14 Mythic tales capability (2026-11-23)

Myth, legend and sacred-story specialisation on the `mythology` category, `mythic-tale` style template (`mythic-paper` default look plus `shadow-lantern`, `painted-folio`, `carved-relief`, all light), `mythic-film` project template, and `Studio.kit.mythic` (`0.5.0`: `mythic.js`, `figures.js`, `figures-human.js`, `armoury.js`). Public-domain museum image search uses `scripts/myth-sources.py`; 3D turnaround renders of the eight mythic figures live in `src/blender/mythic3d/` (`scripts/mythic3d.py`, `tests/test-mythic3d.py`). Entry skills: `mythic-tales` and `mythic-figure-designer`; self-tests in `tests/test-mythic.py` and `tests/mythic-kit/`.

### 0.15 Post-render critic cluster and production principles (2026-11-30)

Read-only editorial QA sits after delivery: `media-critic` orchestrates independent first-pass reviews by `video-critic` (visual execution), `audio-critic` (audio execution) and `narration-critic` (teaching quality and comprehension), reconciling cross-modal findings into `qa/media-review/media-review.md` and `media-review.json`. `motion-graphics-learning` distills recurring evidence-backed craft/narrative lessons from completed `media-critic` JSON reports into the canonical principles log `docs/motion-graphics-principles.md` (classified via `- **Type:**` as `Always`, `Prefer`, `Refrain`, or `Never` across topic sections), while repo/runtime/workflow implementation details live in `docs/motion-graphics-technical-reference.md`.

## 1. End-to-End System Flowchart

The pipeline balances **AI creativity & technical research (LLM)** for research, scripting, and code generation with **deterministic local engines (Kokoro, HyperFrames, FFmpeg)** for audio synthesis, frame-accurate rendering, and quality assurance.

```mermaid
flowchart TD
    subgraph S0["Stage 0: Topic Research & Technical Investigation"]
        Topic["Topic Prompt / Technical Concept"] --> LLM_Research["LLM Analyst / Research Subagent<br/><i>(Literature retrieval, whitepapers, arXiv, docs)</i>"]
        LLM_Research --> FactCheck["Technical Truth & Algorithm Tracing<br/><i>(Formula verification, state machines, edge cases)</i>"]
        FactCheck --> MetaphorMap["Mental Model & Visual Metaphor Design<br/><i>(Abstract math/data to 2D visual primitives)</i>"]
        MetaphorMap --> ResearchJSON["research.json<br/><i>(Strict Schema specs/research-spec.json)</i>"]
        MetaphorMap --> ResearchMD["research.md<br/><i>(Human & LLM Readable Dossier)</i>"]
        ResearchJSON --> ValidateResearch["scripts/validate-research.py<br/><i>(Automated schema validation gate)</i>"]
    end

    subgraph S1["Stage 1: Curriculum & Storyboard Design"]
        ValidateResearch --> LLM_Outline["LLM: Pedagogical Designer<br/><i>(Structures 3-5 progressive learning scenes)</i>"]
        LLM_Outline --> Storyboard["Storyboard Outline<br/><i>(Core claim + visual action per scene)</i>"]
    end

    subgraph S2["Stage 2: Scriptwriting & Phonetics"]
        Storyboard --> LLM_Script["LLM: Voice Scriptwriter<br/><i>(Applies voice-director skill & phonetics)</i>"]
        ResearchJSON -.-> LLM_Script
        LLM_Script --> NarrationJSON["narration.json<br/><i>(Scene text + voice persona)</i>"]
    end

    subgraph S3["Stage 3: Speech Synthesis & Audio Pacing"]
        NarrationJSON --> Kokoro["Local Kokoro 0.9.4 TTS<br/><i>(PyTorch + misaki + espeak-ng)</i>"]
        Kokoro --> AudioClips["audio/s*.wav<br/><i>(24kHz mono PCM WAV)</i>"]
        AudioClips --> ConcatWav["FFmpeg Concat + 0.5s pause.wav buffers"]
        ConcatWav --> FullAudio["audio/narration-full.wav"]
        AudioClips --> Measure["ffprobe Millisecond Duration Measurement"]
        Measure --> Timestamps["Exact Timeline Map<br/>(T_s1, T_s2, T_s3, T_s4, T_end)"]
    end

    subgraph S4["Stage 4: Visual Choreography & Coding"]
        Timestamps --> LLM_Motion["LLM: Motion Graphics Engineer<br/><i>(Applies motion-library-guide & motion-graphics-designer skills)</i>"]
        ResearchJSON -.-> LLM_Motion
        LLM_Motion --> IndexHTML["src/index.html<br/><i>(HTML5 + SVG + GSAP 3 + PRNG)</i>"]
    end

    subgraph S4B["Stage 4B: Sound Design & Foley Choreography"]
        IndexHTML --> HyperExtract["from_hyperframes.py<br/><i>(Detects visual onsets, bursts, cuts)</i>"]
        HyperExtract --> MomentsJSON["renders/moments.json"]
        MomentsJSON --> CueSuggest["suggest_cues.py<br/><i>(Roles: whoosh, click, pop, impact)</i>"]
        CueSuggest --> CuesJSON["renders/cues.json"]
        OpenverseAPI["Openverse CC Catalog<br/><i>(scripts/sfx-openverse.py)</i>"] --> SFXLib["assets/audio/sfx/"]
        EarshotBank["Earshot Procedural Bank<br/><i>(earshot sfx / forge)</i>"] --> SFXLib
        SFXLib --> RealMixer["real-sfx mix.py<br/><i>(Deterministic multi-track placement)</i>"]
        CuesJSON --> RealMixer
        RealMixer --> SFXTrack["audio/sfx-track.wav"]
    end

    subgraph S5["Stage 5: Static Analysis & Linting"]
        IndexHTML --> HFLint["hyperframes lint index.html"]
        HFLint -->|Errors Found| LLM_Fix["LLM: Automated Patching"]
        LLM_Fix --> IndexHTML
        HFLint -->|Clean / 0 Errors| LintPassed["Composition Ready"]
    end

    subgraph S6["Stage 6: Visual Track Rendering"]
        LintPassed --> HFRender["HyperFrames Headless Chromium<br/><i>(--low-memory-mode, 1 worker, ANGLE Metal GPU)</i>"]
        HFRender --> VisualsMP4["renders/visuals.mp4<br/><i>(Silent H.264 video track)</i>"]
    end

    subgraph S7["Stage 7: Optional Cinematic Blending (Veo)"]
        VeoWeb["User / Google Flow Web UI<br/><i>(Prompt: Cinematic 3D Background)</i>"] -.-> RawVeo["assets/generated/raw.mp4"]
        RawVeo -.-> Ingest["scripts/ingest-asset.sh<br/><i>(Normalizes to 720p 30fps silent)</i>"]
        Ingest -.-> LayerVeo["Layered under SVG via &lt;video&gt;"]
        LayerVeo -.-> IndexHTML
    end

    subgraph S8["Stage 8: Multiplexing & Assembly"]
        VisualsMP4 --> Mux["FFmpeg Multi-Track Assembly<br/><i>(amix voice + sfx, -c:v copy -c:a aac -b:a 192k)</i>"]
        FullAudio --> Mux
        SFXTrack --> Mux
        Mux --> FinalMP4["renders/final.mp4<br/>& out/project-name.mp4"]
    end

    subgraph S9["Stage 9: Automated QA Gates & Visual Verification"]
        FinalMP4 --> QAScript["scripts/run-qa-gates.sh"]
        QAScript --> EBUR128["Gate 2: EBU R128 (-21.2 LUFS)"]
        QAScript --> BlackDetect["Gate 3: Blackdetect Gap Audit"]
        QAScript --> EarshotQA["Gate 5: Earshot Acoustic & Spectral Audit"]
        QAScript --> Snapshots["hyperframes snapshot --at timestamps"]
        Snapshots --> LLM_Inspect["LLM: Visual Inspection<br/><i>(Verifies contrast, fonts, layout, seams)</i>"]
        EarshotQA --> SignOff
        LLM_Inspect --> SignOff["Production Certified Delivery"]
    end

    classDef llm fill:#2d1b4e,stroke:#9d4edd,stroke-width:2px,color:#f8f9fa;
    classDef deterministic fill:#142850,stroke:#00a8cc,stroke-width:2px,color:#f8f9fa;
    classDef media fill:#1b4332,stroke:#40916c,stroke-width:2px,color:#f8f9fa;
    classDef human fill:#4a2800,stroke:#e85d04,stroke-width:2px,color:#f8f9fa;

    class LLM_Research,FactCheck,MetaphorMap,LLM_Outline,LLM_Script,LLM_Motion,LLM_Fix,LLM_Inspect llm;
    class ValidateResearch,Kokoro,Measure,ConcatWav,HFLint,HFRender,Mux,QAScript,EBUR128,BlackDetect,Snapshots deterministic;
    class ResearchJSON,ResearchMD,Storyboard,NarrationJSON,AudioClips,FullAudio,Timestamps,IndexHTML,VisualsMP4,FinalMP4 media;
    class VeoWeb human;
```

---

## 2. Component Responsibility Matrix: LLM vs. Deterministic Tools

| Pipeline Component | Role / Tool | Requires LLM? | Why / Rationale |
|---|---|:---:|---|
| **-1. Workspace Governance & Registration** | `workspace-steward` + `scripts/workspace-governance.py` | **PARTIAL** | Enforces 7-domain component placement, schema registration, licensing verification, and automated zero-drift auditing. |
| **0. Topic Research & Technical Investigation** | Literature search, math verification, visual metaphor design | **YES** | Synthesizes complex technical subjects into verified mathematical models, step-by-step state traces, and intuitive visual representations. Eliminates factual hallucinations before scripting. |
| **1. Research Schema Validation** | `scripts/validate-research.py` + `specs/research-spec.json` | **NO** | Deterministic JSON Schema Draft-07 validation ensuring all required research dimensions exist before authoring begins. |
| **2. Pedagogical Scoping & Storyboarding** | Concept structuring & curriculum flow | **YES** | Translates research dossier into 3–5 progressive learning scenes matching target runtime constraints. |
| **3. Scriptwriting & Phonetics** | Spoken narration authoring | **YES** | Writes concise, conversational educational scripts matching pacing limits and applying phonetic respellings for technical jargon. |
| **4. Speech Synthesis** | Local Kokoro TTS 0.9.4 | **NO** | Deterministic neural synthesis on Python 3.12 (24 kHz PCM WAV). Free, local, zero LLM hallucination risk. |
| **5. Audio Timing Measurement** | `ffprobe` / `wave` | **NO** | Exact millisecond duration measurement of rendered audio chunks. Establishes immutable timeline anchor points. |
| **6. Motion Graphics Code** | GSAP 3 + SVG HTML authoring (`motion-library-guide` + `motion-graphics-designer` + `gsap-skills` + `motion-design` + `kinetic-typography` + `epic-design` + `collage-design` + `algorithmic-art`) | **YES** | Vets capabilities via capability catalogue, applies Disney motion principles, and authors GSAP timelines anchored to audio timestamps. |
| **7. Deterministic PRNG** | `mulberry32` algorithm | **NO** | Mathematical pseudorandom number generator ensuring identical frame renders across runs. |
| **8. Composition Linting** | `hyperframes lint` | **NO** | Static analysis CLI checking for syntax errors, DOM validity, and tween overlaps. |
| **9. Visual Rendering** | HyperFrames + Chromium | **NO** | Headless Chrome engine running with ANGLE Metal GPU acceleration. |
| **10. Cinematic Footage (Optional)** | Google Veo / Flow (Web UI) | **NO / Human** | External video generation via consumer browser interface; normalized via `./scripts/ingest-asset.sh`. |
| **11. Sound Design & Foley Sourcing** | Openverse (`sfx-openverse.py`) + Real SFX (`real-sfx`) + Earshot (`earshot forge`/`sfx`) | **PARTIAL** | Sourcing open-source CC assets via Openverse REST API, procedural synthesis with Earshot, and frame-accurate placement on HyperFrames cues via Real SFX. |
| **12. Multi-Track Stream Assembly** | FFmpeg stream multiplexer (`amix` filter complex) | **NO** | Lossless multiplexing of silent visual track with voice narration and sound effects bed (<0.5s runtime). |
| **13. Acoustic, Gap & Sync QA** | FFmpeg filters (`ebur128`, `blackdetect`) + Earshot (`earshot measure`) | **NO** | Mathematical measurement of loudness (-21.2 LUFS), peak clipping, spectral bandwidth, and luminance dropouts. |
| **14. Frame Verification** | Multimodal frame review | **YES** | Visual evaluation of contact sheets and extracted frames to verify contrast, typography, and absence of visual bugs. |

---

## 3. Standardized Research Data Model & Schema

To guarantee predictability across any technical or scientific topic, every project produces a formal research dossier in dual formats:
1. **`research.json`**: Machine-readable data model strictly validated against [`specs/research-spec.json`](specs/research-spec.json). Consumed programmatically by script generators, voice synthesis, and GSAP timeline scaffolders.
2. **`research.md`**: Human- and LLM-readable narrative dossier generated from [`templates/research-template.md`](templates/research-template.md) containing KaTeX math equations, visual metaphor tables, and storyboards.

### 3.1 The Core Pillars of the Research Schema

```mermaid
classDiagram
    class ResearchDossier {
        +Metadata metadata
        +Pedagogy pedagogy
        +GroundTruth ground_truth
        +List~VisualMetaphor~ visual_metaphors
        +AcousticGuidance acoustic_guidance
        +List~SceneBlueprint~ scene_blueprint (deprecated)
    }
    class Metadata {
        +String topic_id
        +String title
        +Enum domain
        +Enum difficulty
        +DurationRange target_duration_sec
        +List~CanonicalSource~ canonical_sources
    }
    class Pedagogy {
        +String problem_statement
        +String core_thesis
        +String mental_model
        +String key_takeaway
        +List~String~ verified_claims
        +List~String~ anti_patterns
    }
    class GroundTruth {
        +List~Entity~ entities
        +List~Equation~ equations
        +List~AlgorithmicStep~ algorithmic_steps
    }
    class VisualMetaphor {
        +String concept_id
        +String abstract_concept
        +Enum visual_archetype
        +List~String~ svg_primitives
        +Enum spatial_anchor
        +String motion_pattern
        +Enum color_token
    }
    class AcousticGuidance {
        +Enum recommended_voice
        +Float speech_rate
        +Float inter_scene_pause_sec
        +List~PhoneticEntry~ phonetic_lexicon
    }
    class SceneBlueprint {
        +String scene_id
        +String title
        +Float target_duration_sec
        +String pedagogical_objective
        +String visual_action
        +List~String~ active_entities
    }

    ResearchDossier *-- Metadata
    ResearchDossier *-- Pedagogy
    ResearchDossier *-- GroundTruth
    ResearchDossier *-- VisualMetaphor
    ResearchDossier *-- AcousticGuidance
    ResearchDossier *-- SceneBlueprint
```

### 3.2 Schema Field Definitions

| Pillar | Key Field | Type / Constraints | Downstream Consumer & Purpose |
|---|---|---|---|
| **`metadata`** | `topic_id` | Kebab-case string (e.g. `raft-consensus`) | Directory and output file naming conventions. |
| | `domain` | Enum (`deep_learning`, `distributed_systems`, etc.) | Determines color palette defaults and visual archetype presets. |
| | `target_duration_sec` | `{ min, max, target }` | Bounds script word count and animation timelines. |
| | `canonical_sources` | List of citations with URLs | Anti-hallucination source grounding. |
| **`pedagogy`** | `core_thesis` | 1–2 sentences | Governs the narrative focus of Scene 1 and Scene 4. |
| | `mental_model` | Spatial/physical analogy | Informs GSAP visual choreographies (avoids sterile floating diagrams). |
| | `verified_claims` | Array of strings | Checklist verified in Stage 9 QA. |
| | `anti_patterns` | Array of strings | Prevents misleading analogies or technical misrepresentations. |
| **`ground_truth`** | `entities` | LaTeX symbols, names, roles | Rendered as text nodes or KaTeX math labels in SVG. |
| | `equations` | LaTeX, spoken form, derivation context | Spoken form directly feeds Stage 2 narration scriptwriting. |
| | `algorithmic_steps` | Ordered state transitions | Determines sequence of scene transitions and state triggers. |
| **`visual_metaphors`**| `visual_archetype`| Enum (`node_network_graph`, `curved_landscape_descent`, etc.) | Selects reusable SVG layouts from `motion-graphics-designer` skill. |
| | `svg_primitives` | List (`circle`, `path`, `rect`, `filter`) | Scaffolds initial DOM elements in `src/index.html`. |
| | `spatial_anchor` | Enum (`canvas_center`, `three_column_layers`, etc.) | Canvas coordinate budget preventing visual overlap. |
| | `motion_pattern` | GSAP pattern description | Guides timeline tween construction (drawSVG, scale pulse, etc.). |
| | `color_token` | Palette token enum | Maps directly to CSS custom properties in the composition. |
| **`acoustic_guidance`**| `recommended_voice` | Enum (`am_adam`, `af_bella`, etc.) | Passed directly to `src/pipeline/tts.py --voice`. |
| | `speech_rate` | Float (`0.75` - `1.25`, default `0.95`) | Passed to TTS engine to tune pacing for dense explanations. |
| | `phonetic_lexicon`| Terms + phonetic respellings | Automatically ingested by Stage 2 to replace jargon in `narration.json`. |
| **`scene_blueprint`** (deprecated) | `scene_blueprint` | Optional array, kept so older dossiers validate | Not written in new dossiers (2026-11-06). Story structure is owned by the `story-writer` (`beatmap.json`, `storyboard.json`); research supplies facts and answers its `research_requests` (`research.md` section 5). Legacy only: `src/pipeline/narration.py` still falls back to it when a project has no `src/narration.json`. |

### 3.3 Automated Research Validation CLI

Before drafting scripts or code, any research dossier must pass validation:

```bash
# Validate a specific research.json:
python3 scripts/validate-research.py projects/<project_name>/research.json

# Or validate by project directory:
python3 scripts/validate-research.py projects/benchmark-neural-network
```

---

## 4. Step-by-Step Production Runbook

### Step 0: Topic Research & Technical Investigation
- **Owner:** LLM Technical Analyst / Research Subagent
- **Input:** Raw topic idea, engineering problem, algorithm, or scientific concept from user.
- **Protocol:**
  1. **Canonical Literature & Documentation Retrieval:** Locate primary sources (original papers, RFCs, official architecture docs, source code) to ensure conceptual grounding.
  2. **Mathematical & Algorithmic Tracing:** Formulate exact formulas (in LaTeX) and step-by-step state machine transitions (e.g., $w_{t+1} = w_t - \eta \nabla L$).
  3. **Anti-Hallucination Fact-Checking:** Verify definitions, constants, and execution semantics against primary sources before any script text is drafted. Reject hand-wavy analogies that mislead technical audiences.
  4. **Visual Metaphor Formulation:** Design concrete 2D geometric and spatial mappings for abstract concepts (e.g., weights $\to$ line stroke widths/opacities; loss $\to$ landscape elevation; tokens $\to$ color-coded vector chips).
  5. **Phonetic & Jargon Identification:** Extract domain terminology, acronyms, and math symbols that require phonetic substitution (e.g., $\nabla \to$ "grad", ReLU $\to$ "ray-loo").
- **Deliverables:**
  - `projects/<project_name>/research.json` (Validated against [`specs/research-spec.json`](specs/research-spec.json))
  - `projects/<project_name>/research.md` (Rich dossier formatted via [`templates/research-template.md`](templates/research-template.md))
- **Gate:** Run `python3 scripts/validate-research.py projects/<project_name>` (Must exit with 0 errors).

---

### Step 1: Script & Scene Definition
- **Owner:** LLM + `voice-director` skill
- **Input:** Validated `projects/<project_name>/research.json` and `research.md`.
- **Action:** Generates `projects/<project_name>/src/narration.json` containing scene IDs, titles, and text scripts. Older dossiers carry a `scene_blueprint` to follow; new ones do not, and the scenes come from the story-writer's beat map (`.claude/skills/story-writer/SKILL.md`).
- **Rule:** Technical terms are phonetically respelled using the `phonetic_lexicon` from the research dossier (e.g., *ReLU* → `"ray-loo"`, *backpropagation* → `"back propagation"`).

---

### Step 2: Speech Synthesis & Audio Measurement
- **Owner:** Deterministic under `voice-director` (`scripts/build-audio.py` using `src/pipeline/narration.py` + `src/pipeline/voicestudio.py` primary, with automatic local `src/pipeline/tts.py` Kokoro fallback + mandatory user fallback notice; single-clip CLI: `.claude/skills/voice-director/scripts/synth-and-measure.py`)
- **Command:**
  ```bash
  python3.12 scripts/build-audio.py <project_slug> --voice-preset technical-explainer
  python3.12 .claude/skills/voice-director/scripts/synth-and-measure.py --text "<scene text>" --preset technical-explainer --out audio/s1.wav
  ```
- **Action:**
  1. Synthesizes each scene to `audio/s1.wav`, `audio/s2.wav`, etc.
  2. Measures exact audio duration using `ffprobe`.
  3. Inserts a `0.5s` silence buffer (`audio/pause.wav`) between clips.
  4. Concatenates all scenes into `audio/narration-full.wav`.
- **Output:** Exact timeline table ($T_0, T_1, T_2, \dots$).

---

### Step 3: Motion Graphics Composition Coding
- **Owner:** LLM + `motion-graphics-designer` skill
- **Input:** Measured timeline timestamps + visual concepts and archetypes from `research.json`.
- **File:** `projects/<project_name>/src/index.html`
- **Mandatory Requirements:**
  1. Set `data-width="1280"`, `data-height="720"`, `data-fps="30"`, `data-duration="<narration_duration>"`.
  2. Instantiate GSAP timeline with `{ paused: true }` and assign to `window.__timelines['root']`.
  3. Never use `Math.random()`. Use seeded `mulberry32` PRNG.
  4. Synchronize scene crossfades using `sceneFade(outId, inId, atTime)` to prevent dark frame dips.

---

### Step 3B: Sound Design, Foley Choreography & Acoustic Verification
- **Owner:** Deterministic + LLM Sound Designer (`real-sfx`, `bg-music`, `earshot`, `openverse`)
- **Protocol:**
  1. **Visual Moment Extraction:** Parse DOM elements and GSAP tweens from `index.html` to extract frame-accurate timestamps for entrances, burst scales, and scene cuts:
     ```bash
     .venv/bin/python .claude/skills/real-sfx/scripts/from_hyperframes.py src/index.html --video renders/visuals.mp4 --out renders/moments.json
     ```
  2. **Asset Sourcing & Generation:**
     - Query Openverse for free Creative Commons sound assets:
       ```bash
       python3 scripts/sfx-openverse.py "whoosh transition" --limit 5 --download --out-dir assets/audio/sfx
       ```
     - Procedurally generate micro-SFX (UI clicks, thocks, cut hits) via Earshot:
       ```bash
       .venv/bin/earshot sfx render click/thock -o assets/audio/sfx/thock.wav
       ```
  3. **Sound Cue Planning:** Map extracted moments to audio roles (whoosh, click, pop, impact) with target levels:
     ```bash
     .venv/bin/python .claude/skills/real-sfx/scripts/suggest_cues.py renders/moments.json --out renders/cues.json
     ```
  4. **Multi-Track Mixing:** Render deterministic audio bed beneath voice narration:
     ```bash
     .venv/bin/python .claude/skills/real-sfx/scripts/mix.py renders/cues.json --out renders/film_sfx.mp4
     cp renders/film_sfx_sfx_track.wav audio/sfx-track.wav
     ```
  5. **Soundtrack Self-Critique:** Audit acoustic quality against calibrated benchmarks:
     ```bash
     .venv/bin/python .claude/skills/real-sfx/scripts/critique.py renders/film_sfx_resolved_cues.json audio/sfx-track.wav
     ```
     Verifies sync (10.0/10), initial hook (<2s), headroom, and stereo-to-mono compatibility.

---

### Step 4: Linting & Preflight Checks
- **Owner:** Deterministic (`hyperframes lint`)
- **Command:**
  ```bash
  cd projects/<project_name>/src && hyperframes lint index.html
  ```
- **Rule:** Must exit with 0 errors before rendering proceeds.

---

### Step 5: Visual Track Render
- **Owner:** Deterministic (HyperFrames + ANGLE Metal GPU)
- **Command:**
  ```bash
  # On 8 GB M2 (or when MOTION_LAB_HOST_PROFILE=8gb): pass --low-memory-mode
  hyperframes render . --fps 30 --quality looks --low-memory-mode --output ../renders/visuals.mp4 < /dev/null
  # On 16 GB M2 (apple-silicon-16gb): studio.py omits --low-memory-mode so HyperFrames uses auto-workers
  ```
- **Hardware Rule (8 GB & 16 GB M2 hosts):** Always serialize heavy jobs under `session-guard.py` and redirect stdin `< /dev/null`. On `<= 8 GB` hosts (or with `MOTION_LAB_HOST_PROFILE=8gb`), `--low-memory-mode` pins the worker pool to 1 and uses screenshot capture to keep RAM below 1.5 GB. On 16 GB hosts, HyperFrames auto-detects RAM (~1.7–2.85 GB peak RSS) unless `--low-memory-mode` is passed; compositions must remain safe for 8 GB portability.

---

### Step 6: Audio-Video Multiplexing
- **Owner:** Deterministic (FFmpeg)
- **Command:**
  ```bash
  # When SFX and background music bed (bgm.wav) are present (legacy render.sh / build-project.sh):
  ffmpeg -y \
    -i ../renders/visuals.mp4 \
    -i ../audio/narration-full.wav \
    -i ../audio/sfx-track.wav \
    -i ../audio/bgm.wav \
    -filter_complex "[1:a]volume=1.0[a_voice];[2:a]volume=0.85[a_sfx];[3:a]volume=0.25[a_bgm];[a_voice][a_sfx][a_bgm]amix=inputs=3:duration=first:dropout_transition=2[aout]" \
    -map 0:v -map "[aout]" \
    -c:v copy -c:a aac -b:a 192k -shortest ../renders/final.mp4

  # Fallback (narration only):
  ffmpeg -y -i ../renders/visuals.mp4 -i ../audio/narration-full.wav -c:v copy -c:a aac -b:a 192k -shortest ../renders/final.mp4
  ```
- **Result:** Fast stream multiplexing with ducked sound effects layer beneath clear speech narration.

---

### Step 7: Automated QA Gates
- **Owner:** Deterministic (`.claude/skills/video-assembler/scripts/run-qa-gates.sh`)
- **Command:**
  ```bash
  ./.claude/skills/video-assembler/scripts/run-qa-gates.sh projects/<project_name>/renders/final.mp4
  ```
- **Verification Gates:**
  1. **Gate 1 (Codec / Streams):** Video is H.264 High Profile (yuv420p) at 1280×720 @ 30fps; Audio is AAC-LC.
  2. **Gate 2 (Loudness):** Integrated loudness measures -21.2 LUFS (±2 LU tolerance) via EBU R128 filter.
  3. **Gate 3 (Black Screen Audit):** Zero unintentional dark gaps during scene crossfades (`blackdetect`).
  4. **Gate 4 (Container Metrics):** Bitrate and duration verification via FFprobe.
  5. **Gate 5 (Earshot Acoustic Verification):** Objective measurement of true peak (< -1.0 dBTP), noise floor (< -50 dBFS), attack/decay times, and spectral energy distribution.

---

### Step 8: Visual Quality Inspection
- **Owner:** LLM Multimodal Vision
- **Command:**
  ```bash
  hyperframes snapshot . --at 3.0,10.0,18.0,25.0 --output ../renders/snapshots
  ```
- **Action:** Review rendered frames via multimodal tool calls (`read_file`) to check typography, alignment, contrast, and absence of visual bugs.

---

## 5. Scalable Directory Layout

```text
motion-graphics/
├── ARCHITECTURE.md                    # System architecture & component flow (this file)
├── README.md                          # Workspace status, verified stack & quickstart
├── CLAUDE.md                          # Claude Code entry point & CLI reference
├── AGENTS.md                          # Hard production rules & agent lifecycle
├── TODO.md                            # Open decisions and follow-ups
│
├── .venv/                             # Local Python 3.12 environment (PyTorch, Earshot 1.0.0, Playwright, Librosa, Pillow)
├── .locks/ .worktrees/                # Shared host lock & parallel-session git worktrees (gitignored)
│
├── docs/                              # Handbooks, vision, audit, principles, ideas backlog
│   ├── VISION.md                      # Business goals, Sinew brand, deliverables, constraints
│   ├── architecture-audit.md          # Baseline 2026-11-02 audit evidence
│   ├── motion-graphics-principles.md  # Canonical learned craft/narrative principles (motion-graphics-learning)
│   ├── motion-graphics-technical-reference.md # Repo, runtime, audio & workflow implementation reference (MGT-*)
│   ├── project-ideas.md               # Backlog behind out/catalogue.html Ideas tab
│   ├── reference-playbook.md          # Technique & precedent index (from 64 reference videos)
│   ├── fitness-studio.md              # Sinew fitness architecture, decisions & checks
│   ├── shot-grammar.md                # Camera, archetypes, transitions & direction checks
│   ├── personality-and-hooks.md       # Narrative personalities, 3-direction hooks & endings
│   ├── explanation-devices.md         # Narrator-job to Studio.comp.* lookup handbook
│   ├── style-templates.md             # Style templates & versioned refinement loop
│   ├── caption-design.md              # Word-timed caption presets & lanes
│   ├── video-forms.md                 # Short, mid & long-form playbooks
│   ├── visual-engines.md              # HyperFrames, Three.js & Blender plate evaluation
│   └── sessions/                      # Committed retrospective session summaries + INDEX.md (session-summary)
│
├── specs/                             # 36 files (30 machine-readable JSON schemas/registries + 6 Markdown guides)
│   ├── brief-spec.json / video-spec.json / storyboard-spec.json / beatmap-spec.json
│   ├── categories.json / video-types.json / format-presets.json / caption-presets.json
│   ├── host-profiles.json / voice-presets.json / voicestudio-storytelling-presets.json
│   ├── explanation-devices.json / shot-grammar.json / personalities.json / hook-formulas.json
│   ├── visual-engines.json / visual-plan-spec.json / module-spec.json / series-spec.json / research-spec.json
│   └── fitness-*-spec.json / narrative-arcs.json / motion-vocabulary.json / qa-report-spec.json
│
├── templates/                         # Production scaffolding templates
│   ├── projects/                      # illustrated-explainer, fitness-explainer, mythic-film
│   ├── blender/plates/                # hero-orbit, light-shafts, particle-field, rigid-collapse
│   └── research-template.{json,md}
│
├── catalogue/                         # Workspace & Motion Capability Catalogue
│   ├── README.md                      # Catalogue documentation & contribution guide
│   ├── index.json                     # Aggregated capability registry manifest
│   ├── schemas/                       # 12 Draft-07 JSON Schemas
│   └── data/                          # Modular atomic records (16 collections)
│       ├── libraries/                 # Evaluated runtime engines (10)
│       ├── primitives/                # Core visual/motion primitives (25)
│       ├── effects/                   # Visual effect archetypes (68)
│       ├── recipes/                   # Parameterized GSAP implementations (60)
│       ├── compositions/              # Reusable scene compositions & devices (30)
│       ├── styles/                    # CSS style systems (15)
│       ├── style-templates/           # Visual-job templates & rules (9)
│       ├── design-profiles/           # Design DNA profiles (24)
│       ├── project-templates/         # Project scaffolds (10)
│       ├── references/                # Reference-extracted techniques (96)
│       ├── reference-sources/         # Reference video evidence records (64)
│       ├── skills/                    # Registered skills (56)
│       ├── tools/                     # Registered CLI tools & scripts (46)
│       ├── agents/                    # Registered agents & subagents (6)
│       ├── integrations/              # External integrations (7)
│       └── shared/                    # Shared specs, kits & runtime assets (17)
│
├── .claude/
│   ├── agents/                        # Subagent definitions (story-writer.md, visual-director.md)
│   └── skills/                        # 52 specialized AI skill folders (incl. critic cluster, voice-studio-use, fitness, mythic, GSAP, governance)
│
├── tools/                             # Submodule toolkits
│   ├── earshot/                       # Earshot 1.0.0 acoustic QA & procedural SFX
│   └── clipwing-skills/               # Open-source Clipwing real-sfx skill
│
├── src/                               # Shared studio & pipeline source code
│   ├── studio/                        # Canonical runtime (1.19.1): core, draw, type, motion, compositions, rig, film, explain, base CSS, styles/ (15), kits/{fitness,mythic}/, vendor/{gsap,three}.min.js
│   ├── pipeline/                      # 21 Python modules + assets/: projects, tts, narration, voicestudio, captions, caption_style, direction, devices, hooks, scriptlint, style_templates, segments, tweens, framerate, hostlock, hostprofile, archetypes, colorscience, profiles, videoscan, browser_stills
│   ├── fitness/tibi/                  # Python master source for 2D Cobalt Sculpt Tibi (exports sculpt-data.js)
│   ├── blender/                       # Headless Blender plate kit (mlab.py, run_plate.py, mythic3d/)
│   ├── narration/ & scenes/           # Legacy narration/scene helpers
│
├── projects/                          # Modules, nested series, and film workspaces (active files tracked, renders/history/ gitignored)
│   ├── <module>/                      # Optional module container with module.json (specs/module-spec.json)
│   │   ├── module.json                # Declares series[] and standalone videos[] in this module
│   │   ├── series-<slug>/             # Series container with series.json (specs/series-spec.json)
│   │   │   ├── series.json            # Declares members[] (sequential or collection)
│   │   │   └── <slug>/                # brief, project, storyboard, poster.jpg, src/_studio/, audio/, qa/, renders/
│   │   └── <slug>/                    # Standalone module video project
│   └── <category>/<slug>/             # Category-grouped video project (non-module categories)
│
├── series/                            # Legacy sequential & collection series groupings (gitignored)
│
├── out/                               # Deliverables & catalogue (active outputs tracked; out/storytelling/ & out/**/archive/ gitignored)
│   ├── catalogue.html                 # Interactive poster grid & editable Ideas workbook (build-catalogue.py)
│   ├── index.html                     # Legacy gallery page
│   └── <category>/                    # <slug>-<format>.mp4, <slug>-<format>-cover.png, archive/
│
├── reference/                         # Reference analysis caches (gitignored: analysis/, design-dna/, design-kb/)
├── assets/                            # Global shared assets (fitness/, images/, library/, audio/ tracked; generated/, library/files/, fitness/tibi/png/ gitignored)
├── scripts/                           # 42 production scripts: studio.py, fitness*.py, visual-director.py, frame-rate.py, frame-review.py, motion-qa.py, motion-catalogue.py, workspace-governance.py, reference-corpus.py, session-guard.py, voicestudio-tts.py, build-catalogue.py, poster.py, build-audio.py, build-project.sh, …
└── tests/                             # 22 standalone test suites + studio-runtime/, reference-derived/, mythic-kit/, prototypes/
```

---

## 6. Production Automation & Single-Command Reproduction

The repository provides five primary automation workflows for scaling:

### 6.1 Scaffolding a New Explainer Project
```bash
./scripts/new-project.sh <project-slug> ["Canonical Title"]
# Example:
./scripts/new-project.sh distributed-consensus-raft "How Does Raft Reach Consensus?"
```

### 6.2 Synthesizing Voice Narration & Measuring Timelines
```bash
python3 scripts/build-audio.py <project-slug> [--speed 1.15] [--voice am_adam]
# Example (20% faster voice speed):
python3 scripts/build-audio.py benchmark-neural-network --speed 1.15
```

### 6.3 Sound Design, Foley Choreography & Acoustic Verification
```bash
# Search and download CC0 sound effects from Openverse:
python3 scripts/sfx-openverse.py "whoosh" --limit 5 --download --out-dir assets/audio/sfx

# Procedurally generate micro-SFX via Earshot:
.venv/bin/earshot sfx render click/thock -o assets/audio/sfx/thock.wav
.venv/bin/earshot sfx render cut_hit/kick -o assets/audio/sfx/kick.wav

# Extract moments and mix sound design for a project:
.venv/bin/python .claude/skills/real-sfx/scripts/from_hyperframes.py projects/btree-database-indexing/src/index.html --video projects/btree-database-indexing/renders/visuals.mp4 --out projects/btree-database-indexing/renders/moments.json
.venv/bin/python .claude/skills/real-sfx/scripts/suggest_cues.py projects/btree-database-indexing/renders/moments.json --out projects/btree-database-indexing/renders/cues.json
.venv/bin/python .claude/skills/real-sfx/scripts/mix.py projects/btree-database-indexing/renders/cues.json --out projects/btree-database-indexing/renders/film_sfx.mp4
cp projects/btree-database-indexing/renders/film_sfx_sfx_track.wav projects/btree-database-indexing/audio/sfx-track.wav

# Measure acoustic metrics with Earshot:
.venv/bin/earshot measure projects/btree-database-indexing/audio/sfx-track.wav
```

### 6.4 End-to-End Build & QA Orchestration
Any project inside `projects/` can be validated, synthesized, sound-designed, linted, rendered, multiplexed, and QA-verified with one command:

```bash
# Run full production lifecycle (Stage 0 -> 9):
./scripts/build-project.sh benchmark-neural-network

# Force audio re-synthesis with custom speed:
./scripts/build-project.sh benchmark-neural-network --speed 1.15 --rebuild-audio
```

### 6.5 Sequential Batch Portfolio Validation
To build and QA-verify the entire workspace portfolio sequentially while safeguarding Apple Silicon memory:

```bash
./scripts/build-all.sh
```

This single command automatically:
1. Validates `research.json` against `specs/research-spec.json`.
2. Synthesizes voice audio clips with pause buffers and writes `audio/timeline.json`.
3. Lints `src/index.html` with `hyperframes lint`.
4. Renders `renders/visuals.mp4` with low-memory safe settings on Apple Silicon.
5. Multiplexes `audio/narration-full.wav` and `audio/sfx-track.wav` into `renders/final.mp4` with FFmpeg `amix`.
6. Runs automated QA gates (Gate 1 stream verification, Gate 2 EBU R128 loudness, Gate 3 black gaps, Gate 4 container bitrate, Gate 5 Earshot acoustic & spectral audit).
7. Exports final deliverable to `out/<project_name>.mp4`.
8. Tabulates build times, file sizes, and QA pass/fail status across all projects.

### 6.6 Audio Stack Automated Verification Suite
To execute the comprehensive 18-point verification test across Openverse, Earshot, Real SFX, and QA Gates:

```bash
.venv/bin/python tests/test-audio-stack.py
```

---

<a id="governance"></a>

## 7. Workspace Governance, Component Registration & Drift Detection

### 7.1 Architectural Purpose & Changes
To prevent undocumented dependencies, unverified licenses, orphaned scripts, and architectural drift across autonomous agent sessions, the workspace incorporates a formal governance subsystem anchored by:
1. **`workspace-steward`**: The governing agent skill enforcing component placement, registration, and documentation synchronization.
2. **`catalogue/`**: The single source of truth registering all 16 workspace component collections (libraries, primitives, visual effects, animation recipes, compositions, styles, style templates, design profiles, project templates, reference techniques, reference sources, agent skills, CLI tools, subagents, integrations, and shared assets).
3. **`scripts/workspace-governance.py`**: An automated, sub-second CLI that audits schema validity, broken paths, unregistered files, and secret exposure.

### 7.2 Skill Coordination & Handoff Contracts
To preserve clear separation of concerns without duplication:

```mermaid
flowchart LR
    Steward["workspace-steward<br/><i>(Governance, Placement, Registration, Architecture Docs)</i>"]
    Guide["motion-library-guide<br/><i>(Capability Selection, Recipe Retrieval, Approval Check)</i>"]
    Designer["motion-graphics-designer<br/><i>(Visual Tokens, Typography, Layout, Scene Execution)</i>"]

    Steward -->|Supplies Verified Registry| Guide
    Guide -->|Recommends Approved Recipes| Designer
    Designer -.->|Proposes New Capability| Steward
```

- **`workspace-steward`**: Owns workspace-wide placement, registration, dependency governance, architecture-document maintenance, and drift auditing.
- **`motion-library-guide`**: Queries the registry to select verified libraries, effects, and animation recipes for scene choreography.
- **`motion-graphics-designer`**: Authors HTML/SVG/GSAP markup implementing selected recipes using aesthetic palette tokens and canvas layout rules.
- **`gsap-core` / `gsap-timeline` / `gsap-plugins` / `gsap-utils` / `gsap-performance`**: GreenSock official skills providing authoritative tweening and timeline syntax.
- **`motion-design`**: LottieFiles motion design principles, timing/easing curves, Disney principles adapted for UI, and 1/3 rules.
- **`algorithmic-art`**: Generative art patterns (flow fields, attractors, shaders) adapted for deterministic HyperFrames rendering.
- **`kinetic-typography`**: Specialized kinetic text reveals, variable-font weight shifts, and accessibility protections (preserving parent `aria-label`).
- **`epic-design`**: Cinematic 2.5D pseudo-3D staging, 6-layer depth system (`data-depth="0"` to `"5"`), hero-companion spatial hierarchy, and automated layer validation without WebGL.
- **`collage-design` (Experimental Skill)**: Procedural mixed-media collage (torn paper deckle edges via SVG filters, blueprint grids, masking tape) rasterized natively in Chromium.
- **`p5-brush` (Experimental Library)**: Natural-media textured brush strokes on WebGL2 canvas; isolated prototype in `tests/prototypes/p5-brush/` validated with bitwise determinism (`PSNR=inf`).
- **`lottie-web` / `text-to-lottie` (Experimental Capability)**: Declarative Lottie JSON vector animations scrubbed deterministically via GSAP timeline (`tests/prototypes/lottie/`).
- **`genjutsu` (Blocked Candidate)**: Evaluated and rejected due to 100% overlap with existing skills and high token overhead. Registered as `blocked` in catalogue.
- **`claude-remotion` (Blocked Candidate)**: Evaluated and blocked as production rendering engine due to React/Webpack build overhead and high memory footprint (>2.2 GB RAM); reusable UI patterns documented for GSAP adaptation. Re-confirmed 2026-11-24 with Revideo (`tool-revideo`, blocked) in `docs/visual-engines.md`.
- **`visual-director` (Experimental Skill + Subagent)**: Routes each scene to HyperFrames, Three.js or a Blender plate (`tool-blender`, experimental), authors and renders plates through `scripts/visual-director.py`, and composites them in HyperFrames (section 0.11).
- **`story-writer` / `creative-director` / `motion-director` / `caption-designer` / `frame-rate` / `kit-release` / `session-handoff` / `session-summary` / `agy`**: Studio phase and workflow skills registered in `catalogue/data/skills/`.
- **`media-critic` / `video-critic` / `audio-critic` / `narration-critic` / `motion-graphics-learning`**: Approved read-only critic cluster and learning skill maintaining `docs/motion-graphics-principles.md` (paired with `docs/motion-graphics-technical-reference.md`) (section 0.15).
- **`fitness*` / `mythic-tales` / `mythic-figure-designer`**: Domain-specialized capability suites built on the studio pipeline (sections 0.10 and 0.14).
- **`wiggle` (Blocked Candidate)**: Evaluated and rejected due to fragile Python dependencies (`lottie[all]`, `cairosvg`, `pillow`) and narrow scope subsumed by Text-to-Lottie.

### 7.3 The 7-Domain Component Placement Taxonomy
All workspace files must strictly reside in their designated domain:
1. **Workspace-Owned Source & Config:** `src/`, `scripts/`, `specs/`, `templates/`.
2. **Agent Skills & Resources:** `.claude/skills/<skill-name>/` (`SKILL.md`, `references/`) and `.claude/agents/`.
3. **Third-Party Dependencies:** Declared via `.venv/` or system package managers; vendoring requires explicit justification under `tools/` with verified upstream licence.
4. **Reusable Motion Components:** `catalogue/data/recipes/`, `catalogue/data/effects/`, `catalogue/data/style-templates/`, `templates/`.
5. **Generated Assets & Outputs:** active `projects/` (including `module.json` and `series.json` manifests), `out/`, and `assets/audio/` are tracked in git; legacy `series/`, `logs/`, `reference/` caches, `out/storytelling/`, `out/**/archive/`, and `projects/**/renders/history/` remain gitignored.
6. **Secrets & Credentials:** Environment variables only. Strictly zero secrets committed to source or catalogue.
7. **Registry Metadata & Architecture:** `catalogue/`, `ARCHITECTURE.md`, `AGENTS.md`, `CLAUDE.md`, `docs/`.

### 7.4 Automated Governance & Drift Audit CLI
Run automated audits across all 8 governance gates: catalogue schemas and cross-references; registered files on disk (including style sheets, templates and runtime implementations); unregistered skills, scripts, shared specs, style systems and project templates; blocked dependencies; architecture references resolving to a real anchor; secret exposure; studio project integrity (vendored runtime matches its lock, generated format files are current); and module/series manifest integrity and drift detection (`projects/*/module.json`, `projects/*/series-*/series.json`, legacy `series/*/series.json`). Machine-local `.venv/` tools missing on a host are warnings, not drift.

```bash
# Run standard governance audit:
python3 scripts/workspace-governance.py

# Run in strict mode (warnings treated as failures):
python3 scripts/workspace-governance.py --strict

# Run full test suite:
python3.12 tests/test-workspace-governance.py
```

## 8. Video Forms & Long-Form Additions (2026-11-08)

- **Forms.** `specs/video-types.json` 2.0.0: `short` (20-60 s, portrait), `mid` (60-180 s, portrait or landscape) and `long` (5-12 min, landscape), replacing `reel`, `long-reel` and `youtube` (kept as aliases). Per-form platforms, formats, window floor, arc, re-hook cadence and complexity budget; 195-285 s is deliberately unassigned. Playbook skills `short-form`, `mid-form`, `long-form`; arcs `explainer-demonstration` and `documentary-chapters`; guide `docs/video-forms.md`.
- **Chapters.** `storyboard.json` `chapters` (title, mechanism, new terms, re-hook); `studio.py validate` checks tiling, length, scene-edge alignment, titles and the per-chapter and film term budgets.
- **Segmented render.** Above 180 s `build_plan` swaps the single `hyperframes render` for `scripts/render-segments.py`: `--start/--end` segments of about 90 s cut at scene edges, checkpoints in `renders/<fmt>/chunks/`, resume after a kill, stream-copy join, frame-count checks. Promotion, stamping, staleness and archiving are unchanged because the output is the same `visuals.partial.mp4`. Verified on a 22 s film (PSNR 43 dB or better against a single pass, kill and resume); not yet run on a 5-12 minute film.
- **Review at length.** `frame-review.py` defaults scale with the film (one sample per 20 s over 3 minutes, scan 2 then 1 fps). The music bed loops under a longer film (`-stream_loop -1`).
- **Not done.** Per-chapter selective re-render (a code edit cannot be traced to one chapter, so any `src/` change restarts the segments; `scene-revise.py` still revises one scene of a finished film); authoring a 12-minute composition as several files (the long-form skill says to write chapter by chapter, but there is no sub-composition tooling); any measurement on a real long film.
