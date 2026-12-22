# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Motion Lab is a portable motion graphics pipeline for Apple Silicon macOS (**8 GB** `apple-silicon-8gb` and **16 GB** `apple-silicon-16gb` baselines in `specs/host-profiles.json`). It produces narrated explainers and multi-format studio videos from `projects/<module>/series-<slug>/<project>/`, `projects/<module>/<project>/`, or `projects/<category>/<slug>/` folders (`src/pipeline/projects.py` resolves module+series, module-standalone, category-grouped, flat, and legacy versioned paths; per `.gitignore`, active `projects/`, `out/`, and `assets/audio/` are tracked while `projects/**/renders/history/`, `out/**/archive/`, `out/storytelling/`, legacy `series/`, `prompts/`, `logs/`, and `reference/` caches stay gitignored). `AGENTS.md` holds the hard production rules, and `ARCHITECTURE.md` section 0 is the design reference for the studio. Read those before changing a render, audio or QA path.

Business context (goals, scale, subjects, non-goals): @docs/VISION.md  
Learned production principles, owner rulings, and runtime safeguards (read before planning, scripting, voicing, composing, or reviewing any film): @docs/motion-graphics-principles.md and @docs/motion-graphics-technical-reference.md

## Hard constraints (read before running anything heavy)

- **One heavy job at a time.** Never run concurrent `hyperframes render`, headless Chrome or Kokoro jobs. Any number of sessions may author in parallel (`session-guard.py session-start <slug>`, one git worktree each), but render, TTS and analysis share one host lock in `.locks/` and queue first-come-first-served. Anything not listed below as self-locking goes through `scripts/session-guard.py` (`run [--slug S] [--cwd D] render -- <cmd>`, `build`, `audio`, `review`); `session-guard.py status` shows the holder, the queue and free memory. Full playbook: `.claude/skills/parallel-session/SKILL.md`.
- **Host profile & render flags:** `studio.py`, `render-segments.py`, `scene-revise.py`, `bakeoff.py`, `build-project.sh`, and `render.sh` read `src/pipeline/hostprofile.py`: hosts with `<= 12 GB` RAM (`apple-silicon-8gb`, or `MOTION_LAB_HOST_PROFILE=8gb`) pass `--low-memory-mode` (`1` worker, `< 1.5 GB` target), while `> 12 GB` hosts (`apple-silicon-16gb`) let HyperFrames auto-detect RAM (~25% faster on 3D scenes at ~2.85 GB RSS). Raw invocations on 8 GB should still pass `--low-memory-mode`, and always redirect stdin: `hyperframes render . --fps 30 --quality looks --output ../renders/visuals.mp4 < /dev/null`. Without `< /dev/null` the rating survey blocks. Run `python scripts/studio.py doctor` to verify hardware profile and toolchain readiness.
- Render duration is not a constraint. Don't cut visual density to save time.
- Never hold back a runtime, preset or template upgrade because it makes earlier videos stale. Make the upgrade, run `studio.py upgrade --all` (re-syncs `src/_studio/`, regenerates entry files, moves superseded renders to `renders/history/`), and re-render what needs it, one build at a time.
- `studio.py build` takes the render lock itself and stamps each render (`renders/<fmt>/visuals.stamp.json`): an edited composition re-renders on its own, and the stale render is first moved to `renders/history/<fmt>/<when>/` (its `out/` copy to `out/<category>/archive/`, or `out/archive/` if uncategorized) with a `history.json` naming the files that changed, so nothing is overwritten. An unstamped legacy render is reused until `studio.py renders <slug> --archive --unstamped` retires it. Renders go to `visuals.partial.mp4` and are renamed only on success. Narration is re-made when `src/narration.json`, `voice_preset`, provider/model/profile, `tts_text`, voice, or speed no longer match what `audio/timeline.json` records (`build-audio.py` uses VoiceStudio first — `kokoro` on 8 GB hosts, `voxcpm2` on 16 GB hosts via `specs/host-profiles.json` and `specs/voice-presets.json` — and falls back to local Python Kokoro with a prominent fallback notice and `fallback_used: true`; it re-synthesises only changed scenes and keeps replaced audio in `audio/history/`); if the new audio moves scene timing, the build stops so the cue times hand-copied into `src/` can be re-timed (`--allow-narration-shift` overrides). `validate` warns on stale narration or `fallback_used: true` and errors when speech outruns `duration_sec`. When `visual-plan.json` has Blender plates, `build` renders stale plates before `lint`. `scene-revise.py` re-stamps the render after a splice, so the mux build keeps it. `build-audio.py`, `src/pipeline/tts.py`, `frame-review.py`, `visual-director.py render`, `studio.py captions --timing words`, `studio.py script --probe`, `anatomy3d-bench.py`, `rig3d-stills.py`, `rig3d-seek.py`, `fitness.py sheets`, `frame-rate.py analyse|convert`, `reference-corpus.py doctor|analyze|strip|listen` and the render stage of `build-project.sh`/`render.sh` take the same host lock themselves (re-entrant under a parent that holds it), so calling them directly is safe. Per-stage timings go to `logs/build-timings.jsonl`. Audit evidence: `docs/architecture-audit.md`.
- TTS goes through `scripts/build-audio.py` (or `.claude/skills/voice-director/scripts/synth-and-measure.py` / `src/pipeline/tts.py` fallback), orchestrated by `.claude/skills/voice-director/SKILL.md`. If the VoiceStudio API (`127.0.0.1:3900`) is unavailable, try starting it by running `voicestudio voices list` in the terminal before falling back to local Kokoro. Never call `/opt/homebrew/bin/kokoro-tts` directly; it breaks on kokoro 0.9.x.
- Use `python3.12` or `.venv/bin/python` for ML, TTS and schema work.

## Delegating to Gemini (`agy`) to save Claude tokens

`agy` (Antigravity CLI, already installed) runs Gemini headless and reads workspace files itself, so only its short answer enters your context. Use the `agy` skill (`.claude/skills/agy/SKILL.md`) for any task that is **low in complexity and large in input or output**: summarizing long files, research dossiers or logs, bulk extraction, boilerplate and first drafts (catalogue records, docs, commit text), mechanical edits, and test-output triage. Call it through `.claude/skills/agy/scripts/agy-ask.sh`, default model `gemini-3.8-flash-medium` (`-m gemini-3.8-flash-low` for mechanical work).

- Delegate before reading or generating a big chunk yourself. Don't delegate what one `Grep` or a small `Read` answers: each call has a fixed overhead and takes 4–30 s.
- Never delegate renders, TTS, QA verdicts, creative review or frame judgment, determinism-critical composition code, architecture or governance decisions, or anything with secrets. Prompts and files go to Google.
- agy cannot write files or run commands unless granted (`-w <exact file>`). Prefer having it return text and writing the file yourself. Never use `--dangerously-skip-permissions`.
- Treat output as a draft: check numbers, names and quotes against the source before they reach narration or on-screen text, validate generated JSON, and read `git diff` after any edit. After two failed delegations on the same task, do it yourself.

## Commands

Setup (once per clone):

```bash
git submodule update --init --recursive        # tools/earshot, tools/clipwing-skills
source .venv/bin/activate && pip install -e tools/earshot
```

Studio projects (`project.json` present), the main path. Every project is exactly one of three forms (`specs/video-types.json`, guide `docs/video-forms.md`), each with a 15 s margin at both ends of its range, and `new` requires `--type`. Each form has its own playbook skill for storytelling, scripting, pacing and editing (`.claude/skills/short-form`, `mid-form`, `long-form`); subject knowledge comes from the brief's categories and the style template:

| `--type` | What | Format | Nominal length | Allowed (with margin) | Render |
| --- | --- | --- | --- | --- | --- |
| `short` | Short-form micro explainer: Hook, Explanation, Payoff | portrait | 20-60 s (45 preferred) | 15-75 s | one pass |
| `mid` | Mid-form focused explainer: Hook, Context, Explanation, Demonstration, Conclusion | portrait or landscape (`--formats`) | 60-180 s | 45-195 s | one pass |
| `long` | Long-form documentary or deep dive, told in chapters | landscape (portrait when the brief asks) | 5-12 min | 285-735 s | segments of ~90 s, resumable |

The form fixes the allowed platforms and formats and the length window. `validate` errors when the project or brief falls outside them (195-285 s belongs to no form: cut it to mid or build it out to long); a legacy brief with no `deliverables.video_type` only gets a warning. The pre-2.0 ids `reel`, `long-reel` and `youtube` are accepted as aliases of `short`, `mid` and `long`. Any form can join a series, and one series may mix forms. A long film's `storyboard.json` carries `chapters` (descriptive title, one mechanism, at most three new terms, a re-hook), checked by `validate`. Above 180 s `studio.py build` renders through `scripts/render-segments.py`: segments cut at scene edges, a checkpoint after each in `renders/<fmt>/chunks/`, resume after a killed build, any `src/` edit restarts. Verified on a 22 s film; no 5-12 minute film has been built yet, so treat the long-form numbers as a first guess.

```bash
python scripts/studio.py new <slug> --template illustrated-explainer --type short|mid|long [--formats portrait|landscape] --category history,finance   # places under projects/<primary-category>/<slug>/
python scripts/studio.py status <slug>                 # lifecycle artefact checklist
python scripts/studio.py doctor [--json] [--strict]    # active host profile (8 GB vs 16 GB), RAM/disk, Python/CLI/Blender readiness
python scripts/studio.py validate <slug>               # schema + cross-reference + determinism lint
python scripts/frame-review.py <slug> --fonts google   # Playwright contact sheets in qa/frame-review/
python scripts/studio.py build <slug> --dry-run        # print per-format plan; runs anywhere
python scripts/studio.py build <slug>                  # render host only: render, mux, QA, deliver to out/<category>/<slug>-<format>.mp4, cover still (qa/story-review.json packaging.cover -> out/<category>/<slug>-<format>-cover.png), then poster.jpg
python scripts/studio.py poster <slug> | --all        # poster.jpg = last non-black frame of the finished film (build does this itself)
python scripts/studio.py review <slug> --init          # then score qa/creative-review.json
python scripts/studio.py hook score "line one" "line two"   # rank hook lines (a lint, not a view predictor) plus clarity notes (bare pronoun, bare unit; never scored); `hook formulas` lists specs/hook-formulas.json
python scripts/studio.py script <slug> [--probe]       # pre-render script and story lint: timed sentence sheet (speed-aware; says "audio is stale" after a rewrite), hook, rhythm, loop, asks, why-table, named_things table, film-time gap audit (narration over 2 s with no visual event, from qa/motion/tweens.json; --probe refreshes it, browser + render lock)
python scripts/studio.py captions <slug> --timing words [--preset id]        # local Whisper word times via hyperframes transcribe (takes the analysis lock itself) -> cues + audio/words.json + the caption design (preset from the style, lane per section); grouping follows the video type, phrase for reels, sentence for YouTube
python scripts/studio.py words <slug> "four degrees"   # film time a phrase is spoken, to snap a storyboard beat to its noun
python scripts/studio.py sync <slug>                   # refresh src/_studio/ from src/studio/
python scripts/studio.py upgrade <slug>... | --all     # after a runtime or preset change: sync + formats, superseded renders -> renders/history/ & out/<category>/archive/
python scripts/studio.py renders [<slug>...] [--archive [--unstamped]]   # render state per format (current/stale + changed files/unstamped/missing)
python scripts/studio.py formats <slug>                # regenerate src/index.<format>.html
```

Direction layer (2026-11-29; handbooks `docs/shot-grammar.md`, `docs/personality-and-hooks.md`; table `specs/shot-grammar.json`). A storyboard scene carries `shot` (archetype, size, view, camera, subject, character) and `mechanism.steps`; the film carries `visual_hook`; the brief carries `voice.personality` (`specs/personalities.json`, default `curious-wit`); the story review carries `hook.directions` (three different mechanisms), `personality` and `ending`. The runtime (1.19.0, all experimental until a render-host review) adds `Studio.space.shot` (11 camera techniques) and `Studio.space.hold`, the transition presets `push-through`, `pan`, `parallax-wipe`, `shape-morph`, `scene-reveal`, `cut-on-action`, `cinematic-dissolve` through `Studio.transition`, and `Studio.comp.dataStory`. Tibi's side-view deep squat has a pose-driven seat (`src/fitness/tibi/rig_seat.py`, sculpt kit 2.3.0).

```bash
python scripts/studio.py direction <slug>      # shot variety and repetition, camera, transitions, hook directions, personality, ending (also under validate "direction:" and motion-qa project)
python tests/test-direction.py                 # specs, schema enums, runtime dispatch, repetition detector, hook directions (pure Python)
```

Modules, series, and categories. `specs/categories.json` lists the 9 subject categories (`technology`, `finance`, `science`, `history`, `mathematics`, `news`, `fitness`, `mythology`, `storytelling`). A brief takes one or more in `categories` (first is primary, and drives `projects/<category>/<slug>/` and `out/<category>/` when not inside a module), and `validate` warns when it has none. Style records may be tagged with `categories`; a style with none is general-purpose. A **module** (`projects/<module>/module.json`, `specs/module-spec.json`) is the top-level container grouping series (`projects/<module>/series-<slug>/series.json`, `specs/series-spec.json`) and standalone videos (`projects/<module>/<slug>/`). A series groups projects as `sequential` (numbered parts) or `collection` (unordered, same theme); the series owns membership, and legacy `series/<slug>/series.json` (gitignored) remains supported:

```bash
python scripts/studio.py module new <slug> --category fitness --title "Fitness"
python scripts/studio.py module add-series|add-video <module> <slug> [--planned]
python scripts/studio.py module show|list|validate [<module>]
python scripts/studio.py series new <slug> --module <module> --kind sequential|collection [--category <c>]
python scripts/studio.py series add <series> <project> [--module <module>] [--part N] [--planned [--type short|mid|long]]
python scripts/studio.py series show|list|validate [<series>] [--module <module>]
python scripts/studio.py new <slug> --template <t> --type short|mid|long [--module <mod> | --series <ser>]
```

Style templates. A style template (`catalogue/data/style-templates/`, `docs/style-templates.md`) is the unit you pick per film and the unit you refine: nine records (`systems-blueprint`, `proof-canvas`, `data-ledger`, `chronicle`, `storybook`, `news-brief`, `science-atlas`, plus `body-lab` for `fitness` and `mythic-tale` for `mythology`). Each binds a style system and a design profile and adds scene grammar, measurable pacing rules, anti-patterns and a versioned revision log. `project.json` pins `style_template: {id, version}`; refine a template, bump its version, and `style check` lists every project that is behind. `validate` prints the same findings as warnings, never errors:

```bash
python scripts/studio.py style recommend <slug>        # or --category finance --text "..."
python scripts/studio.py style show <id> | list
python scripts/studio.py style adopt <slug> <id>       # pin id and current version (also re-pins)
python scripts/studio.py style check [<slug>]          # one project, or the whole portfolio; storyboard `pace` scales the word budget (slow 0.9x, fast 1.1x)
python scripts/studio.py new <slug> --template illustrated-explainer --style-template <id> --category <c>
python tests/test-style-templates.py
```

Fitness films (Sinew brand, mascot Tibi): start with the `/fitness` skill (`.claude/skills/fitness/SKILL.md`), an orchestrator that loads capability skills on demand (`fitness-anatomy`, `fitness-animation`, `fitness-qa`, `fitness-publish`). It specialises the pipeline above; it is not a separate one. Architecture, audit, decisions and open items: `docs/fitness-studio.md` (sections 1–15); look and language: `assets/fitness/STYLE.md`. Tibi exists in 2D (Cobalt Sculpt `2.3.0` with pose-driven deep-flexion seat `rig_seat.py`; master source `src/fitness/tibi/`, exported to `sculpt-data.js` by `fitness.py sculpt`, never edit that file) and in real 3D (Three.js r158, vendored): `anatomy3d.js` (`1.6.0`, integrated `distance` body default since runtime 1.10.0) renders ONE continuous skin whose muscles are surface relief and surface regions with cutaways, isolation and skeleton modes, and `tibi3d.js` (`0.9.0`) + `exercises3d.js` provide shoulder-girdle and 3D exercise families; muscles are never separate objects on the body. Rules and tools: `references/motion-3d.md`.

```bash
python scripts/fitness.py plan "<topic>" [--type short|mid|long]      # pillar, form, visual systems, kit assets, steps
python scripts/fitness.py new <slug> --topic "..." --type mid [--formats landscape]   # fitness-explainer template + dossier skeleton
python scripts/fitness.py exercise <id|list> --goal technique|muscle|mistake|compare  # knowledge record -> visual explanation plan
python3.12 scripts/fitness.py dossier <slug>                           # evidence-graded research/dossier.json
python3.12 scripts/fitness.py review <slug> [--init]                   # 10-dimension rubric; science/anatomy/biomech errors are critical
python3.12 scripts/fitness.py check | library | assets | sheets        # manifest, schema, 3D highlight-role audit; library.js; sheets (render lock)
python3.12 scripts/fitness.py sculpt [--check]                         # regenerate (or check) the 2D Tibi runtime data, then studio.py upgrade --all
node scripts/rig3d-check.js [ids] [--gender m|f]                       # numeric QA of every 3D exercise (continuity, contact, reach, range of motion, phase fidelity)
node scripts/anatomy3d-check.js                                        # anatomical acceptance tests (watertight skin, no protrusion, layer order, registration)
.venv/bin/python scripts/anatomy3d-bench.py [--set angles|poses|modes|all]   # contact sheets to LOOK at (render lock)
.venv/bin/python scripts/fitness-animatic.py <slug>                    # stills per scene + pacing lint, before audio
.venv/bin/python scripts/fitness-qa.py <film.mp4> --expect-audio       # frozen frames, first-frame jump, cuts, rhythm, fps labels, A/V sync, loudness
.venv/bin/python scripts/fitness-gates.py <slug>                       # four review gates; accuracy gates need a human in qa/fitness-signoff.json
.venv/bin/python scripts/fitness-publish.py <slug>                     # titles, chapters, sources, credits, thumbnail, platform fit
.venv/bin/python scripts/fitness-clip.py <film.mp4> --cut name:a:b --out out/dir   # frame-exact clips with honest metadata
python3.12 tests/test-fitness.py && python3.12 tests/test-rig3d.py && python3.12 tests/test-anatomy3d.py
```

Open decisions live in `TODO.md` (root).

Myth and legend films (Hindu, Jain, Buddhist, Greek, Roman, Norse): start with the `mythic-tales` skill (`.claude/skills/mythic-tales/SKILL.md`). Category `mythology`, style template `mythic-tale` (default look `mythic-paper`; alternates `shadow-lantern`, `painted-folio`, `carved-relief`), runtime kit `Studio.kit.mythic` (`0.5.0`, `src/studio/kits/mythic/`), scaffold `--template mythic-film`, public-domain image search `scripts/myth-sources.py`. Storyteller stance: name the telling, attribute belief, never preach or debunk; sacred images stay high and whole. A figure, weapon or aura the kit lacks: the `mythic-figure-designer` skill (heroic human build in `kits/mythic/figures-human.js`, weapons and auras in `kits/mythic/armoury.js`; 2D review sheets `python tests/mythic-kit/render-figures.py [--ids <id>-human]`; 3D turnaround renders in Blender `src/blender/mythic3d/`, `python scripts/mythic3d.py render`).

```bash
python scripts/studio.py new <slug> --template mythic-film --style-template mythic-tale --type short --category mythology
python scripts/myth-sources.py search "<figure> <episode>" --out projects/<slug>/research/plates.json
python tests/test-mythic.py && python tests/test-mythic3d.py
```

Legacy technical explainers (no `project.json`): `./scripts/build-project.sh <slug>` runs the full Stage 0–9 chain. Individual steps: `python3 scripts/validate-research.py projects/<slug>`, `python3 scripts/build-audio.py <slug> [--speed 1.15] [--voice am_adam]`, `./scripts/build-all.sh` for the whole portfolio.

Visual engines (start with the `visual-director` subagent or skill; `ARCHITECTURE.md` section 0.11, evaluation `docs/visual-engines.md`). HyperFrames is always the compositor; Blender 5.2.4 LTS (experimental) only renders plates, opaque MP4 or alpha WebM in `src/plates/`, placed as timed `<video>` layers, never with text. Remotion and Revideo are blocked, Manim proposed:

```bash
python scripts/visual-director.py doctor                 # which engines this host has (Blender pinned 5.2.4)
python scripts/visual-director.py install-blender        # pinned download, SHA-256 checked, unpacked per user (no admin)
python scripts/visual-director.py plan <slug> [--write]  # draft per-scene engine decisions into visual-plan.json
python scripts/visual-director.py add-plate <slug> <id> --template hero-orbit|particle-field|rigid-collapse|light-shafts --scene s2 [--alpha]
python scripts/visual-director.py render <slug> [--plate id] [--preview]   # host render lock; skips plates whose stamp is current
python scripts/visual-director.py check <slug>           # also run by studio.py validate; studio.py build renders stale plates first
python tests/test-visual-director.py
```

Frame rate (start with the `frame-rate` skill; `ARCHITECTURE.md` section 0.12). A studio project goes to 60 fps by a native re-render, never by interpolation; any other finished film is interpolated per frame pair from a probe measured on the film itself:

```bash
python scripts/frame-rate.py audit <slug> [--fps 60] [--apply]      # native path: 30 fps plates, moves that still strobe, motion blur; --apply sets project.json fps
python scripts/frame-rate.py analyse <film.mp4|slug> --fps 60       # leave-one-out probe -> per-pair plan (analysis lock)
python scripts/frame-rate.py convert <film.mp4|slug> --fps 60       # copy / blend / minterpolate per pair (render lock), then verify
python scripts/frame-rate.py sheet <film-60fps.mp4> --plan <plan>   # labelled strips at the review moments: look before delivering
python tests/test-frame-rate.py
```

Catalogue and governance:

```bash
python scripts/motion-catalogue.py validate
python scripts/motion-catalogue.py search "<intent>" --type effect|recipe|primitive|composition|template|style|technique|source
python scripts/workspace-governance.py                 # run after any component change
python scripts/reference-corpus.py report --backlog
python scripts/reference-corpus.py listen <ref-id>... --root <folder>   # speech pace, loudness, accents vs cuts (after analyze; analysis lock)
python scripts/reference-corpus.py playbook [--check]  # regenerate docs/reference-playbook.md from the records
```

Creative intelligence layer (optional; see `specs/creative-intelligence-guide.md`). Use `.venv/bin/python` for these; run heavy ones under `session-guard.py run render --`:

```bash
python scripts/beatmap.py arcs | init <slug> --arc <id> | validate <slug> | storyboard <slug>
python scripts/design-dna.py kb for-beat projects/<slug>/beatmap.json <beat>   # also: measure, extract, verify, validate
python scripts/bakeoff.py run <slug> --beat beat.json --profiles a,b,c         # then: decide
python scripts/assets.py providers | procedural | import | list | export <slug> <ids>
python scripts/motion-qa.py project <slug> --expect-audio                     # objective / measured / judgment; never a creative pass; reads the pinned style template (static-hold limit, label floor, caption band), writes qa/motion/tweens.json
python scripts/scene-revise.py <slug> --scene s3                               # re-render one scene and splice it in
python tests/test-creative-intelligence.py                                     # 54 tests; needs .venv (Pillow, NumPy, jsonschema)
```

Tests. There is no test runner. Each `tests/test-*.py` is a standalone script, so run one file directly:

```bash
.venv/bin/python tests/test-studio-runtime.py      # headless Chromium via .venv Playwright (passes here) or Puppeteer/Chrome; run under session-guard on render host
.venv/bin/python tests/test-video-forms.py         # the three forms, chapters, segment planner, segmented build plan (pure Python)
.venv/bin/python tests/test-short-form.py          # hooks, word-timed captions, script/story lint, tween variety and conflicts (pure Python, no browser)
.venv/bin/python tests/test-explanation-devices.py  # device table, handbook and golden scenes agree; storyboard `device` checks (pure Python)
.venv/bin/python tests/test-direction.py           # specs, schema enums, runtime dispatch, repetition detector, hook directions (pure Python)
.venv/bin/python tests/test-style-templates.py
.venv/bin/python tests/test-motion-catalogue.py
.venv/bin/python tests/test-motion-primitives.py
.venv/bin/python tests/test-reference-corpus.py
.venv/bin/python tests/test-workspace-governance.py
.venv/bin/python tests/test-creative-intelligence.py
.venv/bin/python tests/test-frame-rate.py
.venv/bin/python tests/test-visual-director.py
.venv/bin/python tests/test-fitness.py && .venv/bin/python tests/test-mythic.py && .venv/bin/python tests/test-mythic3d.py
.venv/bin/python tests/test-studio.py              # CLI, QA-gate scripts, build delegation (currently has failures where CHAI points at masala-chai/v1-recipe and review tests reflect 12 vs 17 criteria)
.venv/bin/python tests/test-audio-stack.py         # Suites 1-3 pass; Suite 4 currently fails on [Gate 1/5] label and flat out/btree-database-indexing.mp4 path
```

There is no per-test filter. To narrow a run, edit the file or run the single script you need. `pyproject.toml` configures ruff (`line-length = 100`, rules E/F/W/I); run `ruff check` on the Python you touch.

## Architecture: the big picture

**Two tracks, one toolchain.** Studio projects (`projects/<slug>/project.json`, schema `specs/video-spec.json`) are driven by `scripts/studio.py`. Legacy explainers (no `project.json`) are driven by `scripts/build-project.sh`. `studio.py build` delegates legacy projects to that script, and `build-project.sh` delegates studio projects back to `studio.py build`. Keep both entry points working when you change either one.

**Studio lifecycle: four phases, each ending at a gate** (full table: `ARCHITECTURE.md` section 0.1, steps: `AGENTS.md` section 1).

1. **Brief and research:** `brief.json` sets categories, formats, length range and style template. `research.json`/`research.md` hold facts only, and only when `brief.research.required`.
2. **Story and structure:** check `docs/motion-graphics-principles.md` so past learnings are retained and mistakes are not repeated (`MGL-008`). The `story-writer` subagent presents hook options to the human before starting (`MGL-001`), writes `beatmap.json`, `storyboard.json` and `src/narration.json`, loops with research, and signs off in `qa/story-review.json`. `creative-director` settles the look. **Before starting Phase 3 implementation, present a proper summary of the planned video (scope, format, structure, and key beats) to the human for review and approval (`MGL-009`).**
3. **Audio, visuals and sound, as one sequential loop:** measured audio, then `src/index.html` (plus generated `src/index.<format>.html`) snapped to it, then SFX. They are not parallel: visuals are timed to measured speech, and the heavy steps share the host lock. Ends at the pre-render gate: `studio.py validate` + `frame-review.py`.
4. **Render and review:** `build` (per-format HyperFrames render, FFmpeg mux, QA gates) → `review` → story-writer `retro`.

Specs for each file are in `specs/`, and project templates are in `templates/projects/`.

**Runtime and determinism.** `src/studio/` is the canonical runtime (`studio-core.js` for format, safe area, seeded randomness and timeline registration; `studio-draw/type/motion/compositions/rig/film/explain.js`; `studio-base.css` + `styles/`; `kits/{fitness,mythic}/`; `vendor/{gsap,three}.min.js`). HyperFrames serves only the project folder, so `studio.py sync` copies those 43 files into `projects/<category>/<slug>/src/_studio/` and records SHA-256 hashes in `studio.lock.json`. Edits to the copy are rejected. A runtime change reaches projects through `studio.py upgrade` (version label `Studio.version`, currently `1.20.1`; the full changelog is the comment beside `Studio.version` in `src/studio/studio-core.js`; 1.1.0 added spoken-word caption highlight; 1.2.0 vendored GSAP 3.12.5; 1.3.0 added caption presets and lanes; 1.4.x–1.6.0 added the rig, fitness kit and Sculpt Tibi; 1.7.0–1.14.0 added 3D Tibi/anatomy; 1.15.x added `studio-film.js`, `stations.js`, 3D shoulder girdle and exercise-card floor; 1.16.0 added 3D motion family 3; 1.17.0 added `Studio.fx.flash`, `Studio.fx.containerTransform`, `Studio.type.scramble`, `Studio.type.strike`/`strikeCorrect` and `subject` caption lane; 1.18.0 added `studio-explain.js` explanation devices and `specs/explanation-devices.json`; 1.19.0 added `Studio.space.shot`/`hold`, transition presets via `Studio.transition`, `Studio.comp.dataStory`, and Sculpt `2.3.0` deep-flexion seat). Compositions must register one paused GSAP timeline through `Studio.build`. `studio.py validate` enforces the rules: no `Math.random`, no wall-clock time, no timers or `requestAnimationFrame`, no infinite repeats, and entrances use `fromTo` with `immediateRender`.

**Layouts are composed per format, not cropped.** Each format is set by `specs/format-presets.json`. Authors write one `src/index.html`, and layout adapts through `#root[data-format=…]` rules and `Studio.pick({landscape, portrait, square})`. Sizes use `--u` (1% of the short side) and `--safe-*`, not pixel values.

**Capability catalogue.** `catalogue/data/` holds 16 collections: `libraries`, `primitives`, `effects`, `recipes`, `compositions`, `styles`, `style-templates`, `project-templates`, `design-profiles`, `references` (techniques), `reference-sources`, `skills`, `tools`, `agents`, `integrations`, and `shared`. Each record validates against `catalogue/schemas/`, and `motion-catalogue.py validate` checks cross-references. New components start as `experimental` and are promoted only after a HyperFrames render on the render host. Components with `approved` status need render-host evidence, so don't mark one approved from a Windows or non-Mac host.

**Reference corpus.** Videos stay outside the repo, and `scripts/reference-corpus.py` writes analysis caches to `reference/analysis/` (untracked). Only technique records (`catalogue/data/references/`, 96 records, each with a `family`) and source records (`catalogue/data/reference-sources/`, 64 records) are committed; `listen` adds speech, loudness and accent numbers to a source's `automated.listen` (transcripts stay in the cache), and `playbook` regenerates the grouped index in `docs/reference-playbook.md`, which the story, visual, caption and sound skills read. Learn techniques, never assets. Logos, footage and shot sequences are excluded.

**QA.** Three layers: `scripts/frame-review.py` (Playwright preview: clipped text, safe areas, contrast, dead stretches), `.claude/skills/video-assembler/scripts/run-qa-gates.sh` (the five technical gates: streams, EBU R128 loudness, black gaps, bitrate, Earshot), and `qa/creative-review.json` (17 criteria for new films — 12 core + 5 direction criteria — scored 1–5; older reviews keep 12; passes when every score is ≥3 and the mean is ≥3.5). Automated checks do not replace looking at the frames.

**Critic-skills QA & Learning (post-render review).** For a full editorial and teaching review of a finished video, use the critic cluster. `media-critic` orchestrates: it delegates to `video-critic` (visual execution), `audio-critic` (audio execution) and `narration-critic` (teaching quality, storytelling, comprehension) and synthesises findings into `projects/<...>/qa/media-review/media-review.md` + `media-review.json`. All four critic skills are read-only and do not render, generate audio or mutate project files. Skills live in `.claude/skills/{media,video,audio,narration}-critic/`; `media-critic` discovers specialists by name at those paths. Routing rules: `.claude/skills/media-critic/references/specialist-map.md`. Reusable craft/narrative lessons from completed `media-critic` reports are distilled by `motion-graphics-learning` (`.claude/skills/motion-graphics-learning/`) into `docs/motion-graphics-principles.md`, while repo/runtime/workflow caveats live in `docs/motion-graphics-technical-reference.md`; production agents should consult both docs alongside project rules.

**Audio.** Narration is 24 kHz mono WAV produced under `.claude/skills/voice-director/SKILL.md` (`specs/voice-presets.json`) via VoiceStudio (`kokoro` on 8 GB hosts, `voxcpm2` on 16 GB hosts in `specs/host-profiles.json`), falling back automatically to local Python Kokoro (`src/pipeline/tts.py`) with a visible user fallback notice (`fallback_used: true`), measured durations (`ffprobe`), 0.5 s pause buffers between scenes, and preset pacing (`0.98–1.15×`; do not use `am_adam` for new films per `docs/motion-graphics-technical-reference.md` `MGT-007`). SFX come from `scripts/sfx-openverse.py` (CC0/CC BY, public preview CDN URLs only, never Freesound `apiv2`) or from `.venv/bin/earshot sfx render` (`earshot 1.0.0`). The final mix is FFmpeg `amix` of narration, ducked SFX and a dim background bed sitting 24–28 LU below the narration post-mux (`MGL-011`), all inputs at 48 kHz stereo with `amix normalize=0`. No whoosh sounds on educational scene cross-dissolves.

**Governance.** `.claude/skills/` holds 49 skill folders (including `workspace-steward`, `parallel-session`, `kit-release`, `session-handoff`), and `.claude/agents/` holds `story-writer.md` and `visual-director.md`. Consult `workspace-steward` before adding a library, tool, skill or integration. Never commit secrets or machine-specific credentials.

**Posters.** Every studio project (and rendered legacy version) has `poster.jpg` (plus `poster.json`: source film, time, film length) in its folder. It is the last non-black frame of the finished film (the primary format's current render, else the newest in `renders/history/`), made by `scripts/poster.py`. `studio.py build` makes it as its last stage and `build-project.sh` after the legacy export, so a new project gets one without a separate step; re-run `studio.py poster <slug>` after a `scene-revise` splice. Posters are small (about 100 KB each). The catalogue (`python3 scripts/build-catalogue.py` -> `out/catalogue.html`) shows the poster on every tile, tags it with a video type (the brief's `video_type`, else by the film's length: up to 60 s short, up to 180 s mid, longer long) and a progress stage (in production, rendered, reviewed, plus a re-render flag). The story-writer's publishing cover is a separate, chosen frame (`qa/story-review.json` `packaging.cover`), which `studio.py build` exports per format to `out/<category>/<slug>-<format>-cover.png` (or `out/<slug>-<format>-cover.png` when uncategorized) after delivery; the poster is the workspace's own thumbnail.

**Ideas backlog.** `docs/project-ideas.md` is the source of the catalogue's Ideas tab, an editable sheet (add, edit, delete, sort, search, paste rows from Excel, copy out for Excel) split into sheets by video length (`reel`, `long-reel`, `youtube`). Every idea carries a `[length]` tag, which the builder requires. The sheet keeps edits in the browser only: use its "Download .md" and save the file over `docs/project-ideas.md`, then rebuild with `python3 scripts/build-catalogue.py`. The download matches the file's own format byte for byte.

**Output paths.** Projects live under `projects/<module>/series-<slug>/<project>/`, `projects/<module>/<project>/`, or `projects/<category>/<slug>/` (flat `projects/<slug>/` still resolves) and finished files go to `out/<module_or_category>/<slug>-<format>.mp4` (or `out/<slug>-<format>.mp4` if uncategorized). Per `.gitignore`, active `projects/` (including `module.json` and `series.json`), `out/`, and `assets/audio/` are tracked, while `projects/**/renders/history/`, `out/**/archive/`, `out/storytelling/`, legacy `series/`, `prompts/`, `logs/`, and `reference/` caches stay out of git. Locally, `studio.py validate` and `workspace-governance.py` verify that generated `src/index.<format>.html` files match `src/index.html` and `project.json` and that module/series manifests match folders on disk.

## Conventions

- Project folders hold versions (`v1`, `v3-studio`, `archive/`), and `archive/` is for superseded work. Don't delete old versions to make room.
- Visual defaults: light off-white canvas (`#FBFBFA` / `#F5F3EF` / `#F4EFE6`) with vermilion, ultramarine, marigold, emerald and charcoal accents. Dark themes only when the brief asks for them. Keep `editorial-light` as the default style.
- Anti-laziness rule: narration must never play over a static frame. The visual should change every 2–3 seconds, using multi-beat scenes, progressive reveals and continuous drift.
- Format sizes: landscape 1280×720, portrait 720×1280, square 1080×1080, all at 30 fps. Scale to 1080p or 60 fps only when the brief asks for it.
- Non-Mac hosts (Windows) have no HyperFrames, FFmpeg or Kokoro. There, run `studio.py validate`, `frame-review.py` and `studio.py build --dry-run`, and never claim a render or loudness result that you did not produce.
