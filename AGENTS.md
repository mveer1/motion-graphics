# Operational Guide for AI Agents (AGENTS.md)

This repository is optimized for motion graphics production on Apple Silicon macOS. **Claude Code is the primary owner of this repository**; its entry point is `CLAUDE.md`. Editor configuration for VS Code remains in `.vscode/` and `.github/copilot-instructions.md`.

---

## 0. Workspace Governance Entry Point (`workspace-steward`)
Whenever discovering, introducing, installing, modifying, registering, or retiring any workspace component (libraries, tools, skills, subagents, integrations, shared assets):
- **Always consult `workspace-steward` first** before creating files, changing dependencies, or altering architecture.
- Enforce the **7-Domain Placement Policy** (`.claude/skills/workspace-steward/references/component-placement-policy.md`). Never copy third-party code without licence clearance and explicit justification.
- Ensure every component in active use is registered in `catalogue/data/` conforming to `catalogue/schemas/`.
- **Zero Secrets Rule:** Never commit secrets, private keys, API tokens, or machine-specific credentials to source code or catalogue records.
- Run `python3 scripts/workspace-governance.py` after component changes to verify schema validity and detect drift.

---

## 1. Mandatory Production Lifecycle
Before starting Phase 1–4 on any film, the orchestrating agent must read `docs/motion-graphics-principles.md` and `docs/motion-graphics-technical-reference.md` alongside the lifecycle rules below.
Two tracks share one toolchain (details: `ARCHITECTURE.md` section 0):

**Studio projects** (any deliverable: explainer, promo, kinetic type, recipe, title sequence; any project with `project.json`) run in four phases. Each phase ends at a gate. A later phase sends a problem back to the phase that owns it instead of patching around it.

*Phase 1: brief and research.*
1. `python scripts/studio.py new <slug> --template <id> --type short|mid|long [--module <mod> | --series <ser>]` (templates: `python scripts/motion-catalogue.py list` or `templates/projects/`). Projects under a module live at `projects/<module>/series-<slug>/<project>/` (declared in `series.json`, `specs/series-spec.json`) or standalone at `projects/<module>/<slug>/` (declared in `module.json`, `specs/module-spec.json`); validate with `studio.py module validate` and `studio.py series validate`.
2. `brief.json` (Stage 0) records:
   - objective, audience, categories and platforms;
   - formats: only those asked for, default portrait;
   - `deliverables.video_type` (`short`, `mid` or `long`, `specs/video-types.json`, guide `docs/video-forms.md`) and `deliverables.duration_sec`: short-form is 20-60 s (45 s preferred, portrait), mid-form is 60-180 s (portrait or landscape) and long-form is 5-12 minutes (landscape, told in `storyboard.json` `chapters`, rendered in resumable segments), each with a 15 s margin; the form fixes the allowed platforms and formats; each form has its own playbook skill (`short-form`, `mid-form`, `long-form`). The old ids `reel`, `long-reel` and `youtube` still work;
   - 1-3 genuinely distinct creative directions, the selected one and why.

   Pin a style template (`studio.py style recommend|adopt`): it fixes the scene grammar and the pacing rules the story is checked against. Pick a registered style system (default `editorial-light`: off-white or lighter background with warm, high-contrast, vibrant colors; dark themes only when explicitly requested). Narration only when the brief asks for it.
3. Research (Stage 0R) only when `brief.research.required`: `technical-researcher` writes `research.json` and `research.md`. They hold facts, ranges and disputes, never a scene plan. **Gate:** `validate-research.py` exits 0.

*Phase 2: story and structure.*
4. The `story-writer` subagent writes the story: arc, beat map, hook, a `why` per scene, planned visual beats and the narration script (`.claude/agents/story-writer.md`; rulebook `.claude/skills/story-writer/SKILL.md`). Its research requests go to `technical-researcher`, then it is called again, until it decides the story is complete.
5. `creative-director` runs the style bake-off on the anchor beat and records the design profile. A beat that cannot be pictured goes back to the story-writer. **Gate:** `qa/story-review.json` says `complete`. `studio.py validate` warns when it is missing, not complete, or the story changed after sign-off.

*Phase 3: audio, visuals and sound, as one loop.* The steps run in order within each pass, never in parallel: visuals are timed to measured speech, and TTS, Whisper and frame review share the host lock. Only timing-independent scaffolding (layouts, components, assets) may be written while audio synthesizes.
6. **Audio:** `voice-director` is the authoritative skill for voice preset selection (`specs/voice-presets.json`), device defaults (`8 GB -> kokoro`, `16 GB -> voxcpm2` via `specs/host-profiles.json`), respellings, and speed. `build-audio.py` synthesizes via VoiceStudio first, falls back to local Python Kokoro (`src/pipeline/tts.py`) on failure with a mandatory user-facing fallback notice (`fallback_used: true` in `audio/timeline.json`), and measures durations. `studio.py captions <slug> --timing words` writes word-timed captions, the caption design (preset from the style, a lane and size per section, emphasised numbers) and `audio/words.json`; the `caption-designer` skill and `docs/caption-design.md` say how to style and place them, and the story-writer marks a scene `caption_lane: upper` when its lower third is busy. `beatmap.py storyboard <slug>` re-derives scene times from the measured audio.
7. **Visuals:** `src/index.html` on the vendored runtime (`src/_studio/`, synced from `src/studio/`; never edit the copy).
   - **Engine per scene first** (`visual-director` subagent/skill): HyperFrames is the compositor and the default; Three.js in the page for stylised 3D; a Blender plate (`scripts/visual-director.py`, `visual-plan.json`) only for light transport, volumetrics, simulations or real camera depth. Plates render under the host lock and never carry text.
   - Compose each format with `--u`, `--safe-*`, `#root[data-format]` rules and `Studio.pick`, never hard-coded pixel sizes.
   - Snap each beat to the word it illustrates (`studio.py words`).
   - Follow the **Anti-Laziness Mandate**: zero static visual freezes while narration is speaking. Progression must be meaningful (a mechanism animated state by state, a camera move with a reason); particles, drift and glow alone do not count.
8. **Sound** (Stage 4B): SFX from the animation moments, plus the dim themed bed.
9. **Loop:** when a scene's timing or words must change, edit that scene. `build-audio.py` re-synthesizes only changed scenes; re-time only that scene. A change to the words goes back to the story-writer for a `review` pass.

   **Gate (pre-render review):**
   - `python scripts/studio.py validate <slug>`: script and story lint, story sign-off, template rules (`studio.py script <slug>` shows the full timed sentence sheet);
   - `python scripts/frame-review.py <slug> --fonts google`: look at the contact sheets;
   - `motion-qa.py composition`: motion variety, tween conflicts and narration gaps (it also caches `qa/motion/tweens.json`, which `studio.py script` and `validate` audit for narration over 2 s with no visual event).

   Fix and repeat. After any `src/studio/` or `specs/format-presets.json` change, run `studio.py upgrade --all`: never skip an upgrade because old videos go stale; their renders move to `renders/history/`.

*Phase 4: render and review.*
10. Render host only: `python scripts/studio.py build <slug>` (per-format render, 3-track audio mux with voice, SFX and dim themed background music bed, QA with expectations, the cover still named in `qa/story-review.json` `packaging.cover` to `out/<slug>-<format>-cover.png`).
11. `python scripts/studio.py review <slug> --init`, then score `qa/creative-review.json` with evidence. Route a failure to its owner: story (arc, script pacing) to phase 2; picture and sound to phase 3. Then run the story-writer `retro <slug>`, and use `motion-graphics-learning` on completed `media-critic` reports (`qa/media-review/media-review.json`) to maintain `docs/motion-graphics-principles.md`. A problem that will recur is fixed in the rules, not only in the film: visual ones in the style template, story ones in the story-writer rulebook, cross-film craft principles in `docs/motion-graphics-principles.md`, and repo/runtime/workflow caveats in `docs/motion-graphics-technical-reference.md`.

**Legacy technical explainers** (no `project.json`) keep the original stages below; `scripts/build-project.sh` behaves as before.

**Reference videos** (the user supplies examples to learn from): use `reference-analyst`. Videos stay outside the repository; `scripts/reference-corpus.py ingest` then `analyze --pending --root <folder>` and `listen --pending --root <folder>` (speech pace, loudness, accents against cuts and speech) write evidence to the untracked `reference/analysis/`; inspect it in batches of 8, write source and technique records, run `python scripts/motion-catalogue.py validate`, `python scripts/reference-corpus.py report --backlog` and `python scripts/reference-corpus.py playbook`. What the corpus teaches (transitions by meaning, sound placement, pace, captions) is in `docs/reference-playbook.md`; story, visual, caption and sound skills read it. Learn techniques, never assets: brand marks, characters, footage and shot sequences are excluded (`ARCHITECTURE.md` section 0.8).

Every explainer video produced in this repository must follow the phased lifecycle defined in `ARCHITECTURE.md`:
1. **Stage 0 (Research & Investigation):** Research the technical domain, verify formulas/algorithms, formulate visual metaphors, and produce both `projects/<project_name>/research.json` (validated against `specs/research-spec.json` via `scripts/validate-research.py`) and `projects/<project_name>/research.md`. **Never** write scripts before validating the research dossier.
2. **Stage 1 & 2 (Storyboarding & Voice Script):** Generate `narration.json` using the `voice-director` skill and phonetic respellings.
3. **Stage 3 (Speech Synthesis & Measurement):** Synthesize voice clips with `scripts/build-audio.py` (VoiceStudio primary: `kokoro` on 8 GB Mac, `voxcpm2` on 16 GB Mac; automatic `src/pipeline/tts.py` Kokoro fallback with user notice) and measure exact millisecond durations via `ffprobe` to build the timeline map.
4. **Stage 4 (Motion Graphics Composition):** Search the capability catalogue (`scripts/motion-catalogue.py search`) via `motion-library-guide` to select approved capability recipes and verify dependency states, then author `src/index.html` using GSAP 3 timelines anchored to measured timestamps (`motion-graphics-designer` skill). Adopt off-white / light backgrounds with warm, vibrant, high-contrast colors by default. Strictly enforce the **Anti-Laziness Mandate**: zero static visual freezes while narration speaks.
5. **Stage 4B (Sound Design & Foley Choreography):** Extract animation moments from `src/index.html` via `from_hyperframes.py`, source CC0 assets via `scripts/sfx-openverse.py` or synthesize micro-SFX via `.venv/bin/earshot sfx render`, plan cues with `suggest_cues.py`, render `audio/sfx-track.wav` with `real-sfx mix.py`, and prepare a verified instrumental, length-matched background music bed (`audio/bgm.wav`) via the `bg-music` skill to hook viewer attention.
6. **Stage 5–6 (Lint & Render):** Lint with `hyperframes lint`, render visuals non-interactively with `hyperframes render --low-memory-mode < /dev/null`.
7. **Stage 8 (Multi-Track Multiplexing):** Combine visuals, voice narration, ducked SFX bed, and dim themed background music bed with FFmpeg `amix`.
8. **Stage 9 (Automated QA & Verification):** Execute `run-qa-gates.sh` verifying all 5 gates (Streams, EBU R128 loudness, black gaps, bitrate, and Earshot acoustic metrics).
9. **Poster:** `studio.py build` (and `build-project.sh`) finish by making `poster.jpg`, the last non-black frame of the finished film (`scripts/poster.py`). Every project must have one; if a build did not make it, run `python scripts/studio.py poster <slug>`, then refresh the catalogue with `python3 scripts/build-catalogue.py`.

---

## 2. Project-Specific Skills

Specialized skills are available under `.claude/skills/`:
- **`workspace-steward`**: Workspace-wide governance over component discovery, 7-domain placement policy, registration, licensing audit, architecture documentation, and automated drift detection (`scripts/workspace-governance.py`).
- **`technical-researcher`**: Stage 0 deep research, mathematical truth verification, visual metaphor archetypes, and `research.json` schema validation. Answers the story-writer's research requests; writes no scene plan.
- **`fitness`**: entry point for fitness, exercise-science, running and gym films in the Sinew brand (mascot Tibi): pillar and form classification, brand and kit routing, evidence-graded research dossier, and the 10-dimension fitness rubric on top of the normal lifecycle (`scripts/fitness.py`, `specs/fitness-spec.json`, runtime kit `src/studio/kits/fitness/`).
- **`mythic-tales`**: entry point for myths, legends and sacred stories (Hindu epics and Puranas, Jain and Buddhist tales, Greek and Roman, Norse) on the `mythic-tale` style template: storyteller stance, tradition packs with iconography checklists, public-domain museum plates (`scripts/myth-sources.py`), the four mythic looks (`mythic-paper`, `shadow-lantern`, `painted-folio`, `carved-relief`), runtime kit `src/studio/kits/mythic/` and an iconography gate on top of the normal lifecycle.
- **`mythic-figure-designer`**: draws new mythic figures, weapons, props and auras on demand when a plot needs them. It researches each one on the web (primary texts, museum iconography, the tradition's own art, modern heroic art for technique only) and writes an identity block. It then builds the figure in code on the heroic human build (`kits/mythic/figures-human.js`) and the armoury (`kits/mythic/armoury.js`), and finishes with review sheets (illustrated, silhouette, paper) and `tests/test-mythic.py`. New libraries need approval (`references/tooling.md`).
- **`short-form` / `mid-form` / `long-form`**: the three forms' playbooks for storytelling, scripting, pacing and editing (`specs/video-types.json`, `docs/video-forms.md`). Subject knowledge comes from the category and style template; the form decides structure, length, re-hook cadence and budget.
- **Direction (2026-11-29)**: `docs/shot-grammar.md` and `docs/personality-and-hooks.md`. Every film has a personality (default `curious-wit`), three hook directions of different mechanisms with a visual hook, a `shot` per scene (archetype, size, camera, character role) and an `ending`; `studio.py direction <slug>` reports repetition and missing pieces. Camera and transitions: `Studio.space.shot`, `Studio.space.hold`, `Studio.transition` presets. Experimental until a render-host review.
- **`story-writer`** (subagent `.claude/agents/story-writer.md`, rulebook `.claude/skills/story-writer/`): phase-2 story lead. Owns the arc, beat map, hook, goal and share reason, planned visual beats, narration words and packaging; signs off in `qa/story-review.json`; runs `retro` after a creative review and keeps the story lessons log.
- **`motion-library-guide`**: Capability catalogue navigation, dependency vetting, approval states (approved/proposed/blocked), verified licensing, and deterministic GSAP animation recipes.
- **`motion-graphics-designer`**: Color palettes, layout rules, GSAP 3 animation patterns, and deterministic PRNG rules.
- **`visual-director`** (subagent `.claude/agents/visual-director.md`): per-scene engine decision (HyperFrames compositor, Three.js in the page, Blender plates), plate authoring on the `src/blender/` kit and templates, previews, plate rendering under the host lock, and compositing plates as timed `<video>` layers (`scripts/visual-director.py`, `specs/visual-engines.json`, evaluation `docs/visual-engines.md`). Remotion and Revideo are blocked; Manim is proposed only.
- **`reference-analyst`**: Reference video ingest and analysis (`scripts/reference-corpus.py`), source and technique records with observation separate from interpretation, capability classes (native, approximation, additional dependencies, resource-constrained, research required), provenance, brand-asset exclusion and the capability backlog.
- **`gsap-core` / `gsap-timeline` / `gsap-plugins` / `gsap-utils` / `gsap-performance`**: Official GreenSock AI skills for GSAP 3 core tweens, timeline choreography, plugin registration, and rendering performance.
- **`kinetic-typography`**: Specialized kinetic typography choreography, overflow mask reveals, variable-font weight shifts, and accessibility protections (preserving screen-reader `aria-label` on text mutations).
- **`motion-design`**: LottieFiles motion design principles, Disney animation principles adapted for UI, timing/easing curves, hero staging, and 1/3 rules (motion distance $\le 33\%$, max 3 simultaneous dynamic elements).
- **`epic-design`**: Cinematic 2.5D pseudo-3D staging, 6-layer depth system (`data-depth="0"` to `"5"` with standardized parallax/scale/blur tokens), hero-companion spatial hierarchy, and directional clip-path transitions without WebGL.
- **`collage-design`**: Procedural mixed-media collage styling (torn paper deckle edges via SVG `feTurbulence`, blueprint grids, cut masking tape, halftone patterns) rasterized natively via headless Chromium.
- **`algorithmic-art`**: Generative and algorithmic art systems (flow fields, attractors, shaders) adapted for deterministic HyperFrames rendering.
- **`voice-director`**: Authoritative owner of voice presets (`specs/voice-presets.json`), host-dependent VoiceStudio defaults (`8 GB -> kokoro`, `16 GB -> voxcpm2`), VoiceStudio primary -> local Kokoro fallback execution with mandatory fallback notice, speech pacing, silence buffers, and phonetic pronunciations.
- **`bg-music`**: Selects, screens for zero vocals/words, trims/cuts/crossfade-merges, and loudness-normalizes background music beds (`audio/bgm.wav`) by project theme and exact duration.
- **`real-sfx`**: Sound design and foley placement for motion graphics; extracts cues from HyperFrames compositions (`from_hyperframes.py`), maps visual events to real recordings, and renders balanced SFX audio tracks.
- **`earshot`**: Acoustic verification, sync measurement, loudness/spectral checks, and procedural sound synthesis (`earshot forge`/`sfx`).
- **`video-assembler`**: Render profiles, low-memory management, multi-track FFmpeg multiplexing, and automated QA gates.
- **`frame-rate`**: 30 fps to 60 fps or higher. A studio project is re-rendered natively at the new rate after `scripts/frame-rate.py audit <slug>` (30 fps video layers, moves that still strobe at the target rate, stepped motion, page motion blur; `--apply` sets `project.json` `fps`). Any other finished film is interpolated per frame pair (copy, blend or FFmpeg motion-compensated) from a leave-one-out probe on the film itself (`analyse`, `convert`, `verify`, `sheet`). The probe takes the analysis lock and conversion the render lock. Never deliver an interpolated studio film when a native render is possible.
- **`motion-graphics-learning` & `docs/motion-graphics-principles.md`**: Distills consolidated `media-critic` reports (`projects/**/qa/media-review/media-review.json`) into `docs/motion-graphics-principles.md` (craft/narrative principles `MGL-*`), paired with `docs/motion-graphics-technical-reference.md` (repo/runtime/workflow reference `MGT-*`). All production agents should consult both docs alongside phase rules.
- **`session-summary` & `docs/sessions/INDEX.md`**: Writes and validates committed retrospective session summaries (`Topics Covered`, `Shortcomings`, `Learnings`, `Alternate Approaches`) under `docs/sessions/` after each completed work session.

---

## 3. Sound Effects & Audio Sourcing Engine
- **Openverse Asset Sourcing:** Use `scripts/sfx-openverse.py "<query>" --limit <N> --download --out-dir assets/audio/sfx` to search and retrieve free, Creative Commons CC0 / CC BY sound assets (whooshes, UI clicks, risers, impacts, ambient music loops) with zero API keys.
  - *CRITICAL:* Never attempt downloading Freesound `apiv2` URLs which require authentication. Always use the public preview CDN URL in `item["url"]`.
- **Dim Themed Background Music / Ambient Bed:** Every explainer video incorporates a continuous, dim background music bed matching the project theme (e.g. minimalist techno pulse for finance/crises, modular synth drone for AI/systems, warm acoustic/marimba for lifestyle/recipes) sitting `24–28 LU` below the narration in the final mix (about `-40` to `-44 LUFS` in a `-16 LUFS` master; `docs/motion-graphics-principles.md` `MGL-011`). This eliminates dead air, hooks viewer attention, and sustains engagement.
- **Prohibit Transition Whooshes in Educational Explainers:** Do NOT use whoosh sounds on scene cross-dissolves in educational explainers. Scene transitions should be visually seamless and sonically transparent.
- **Tactile Micro-Sound Foley:** Punctuate data changes, counter rolls, chart draws, and badge reveals with subtle tactile micro-sounds (soft thuds, switch clicks, typewriter runs at `-12` to `-18 dB` below voice).
- **Procedural Sound FX:** Use `.venv/bin/earshot sfx render <id> -o <path.wav>` for instant, zero-latency code-synthesized micro-sounds (pops, thocks, clicks, chime runs).
- **Acoustic Quality Audit:** Use `.venv/bin/earshot measure <file>` or `run-qa-gates.sh` to measure true peak, integrated loudness, noise floor, and frequency bands.

---

## 4. Hardware & Memory Management (CRITICAL)
- **Host Baselines (`specs/host-profiles.json`, `src/pipeline/hostprofile.py`):** Dual-device Apple Silicon baseline supporting both **8 GB** (`apple-silicon-8gb`, M2 8 GB) and **16 GB** (`apple-silicon-16gb`, M2 8 cores, 16 GB) hosts. Compositions must remain portable within the 8 GB ceiling (`<= 1.5 GB` per-worker Chromium budget, `<= 1M` polys in default Blender plates, segmented render above `180 s`). Override detection anytime with `MOTION_LAB_HOST_PROFILE=8gb|16gb|auto` and inspect with `python scripts/studio.py doctor`.
- **Rules:**
  - **NEVER** run parallel heavy jobs (HyperFrames renders, headless Chrome batches, Kokoro TTS, Blender renders): `session-guard.py` and `hostlock.py` serialize heavy work on BOTH 8 GB and 16 GB hosts.
  - **HyperFrames memory flag:** On `<= 8 GB` hosts (or with `MOTION_LAB_HOST_PROFILE=8gb`), ALWAYS pass `--low-memory-mode` to pin the worker count to 1 and use screenshot capture; `studio.py`, `render-segments.py`, `scene-revise.py`, `bakeoff.py`, `build-project.sh`, and `render.sh` do this automatically via `hostprofile.py` (`apple-silicon-8gb` -> `--low-memory-mode`, `apple-silicon-16gb` -> HyperFrames RAM auto-detect).
  - **NON-INTERACTIVE RENDER INVARIANT:** Always execute `hyperframes render` with stdin redirected: `< /dev/null` (e.g., `hyperframes render . --fps 30 --quality looks --low-memory-mode --output ../renders/visuals.mp4 < /dev/null` on 8 GB hosts) to prevent the interactive rating survey prompt from blocking autonomous execution.
  - **RENDER TIME IS NOT A CONSTRAINT (ANTI-LAZINESS DIRECTIVE):** Apple Silicon M2 memory management rules are strictly about **concurrency and worker limits** to prevent RAM exhaustion. **Render duration is NOT a constraint — time is not a concern.** Whether rendering takes 30 seconds or 3 minutes is completely acceptable. Agents must **NEVER** hold back on visual richness, animation density, kinetic choreography, or multi-step evolutions out of fear of render time or hardware warnings. The framework must NOT be lazy.
  - **Python Environment:** Always invoke `python3.12` (or rely on auto-delegating wrappers) for ML/TTS and schema validation.
  - **Supported Aspect Ratios & Formats:**
    - **Landscape (Default):** `1280×720 @ 30fps` (16:9).
    - **Vertical Reel / Shorts:** `720×1280 @ 30fps` (9:16) with top chapter/progress indicator, headline group (`top: 90–110px`), hero stage (`top: 320–780px`), bottom takeaway card (`bottom: 90–130px`), and safe zones (`top: 80–128px`, `bottom: 120–256px`).
    - **Square:** `1080×1080 @ 30fps` (1:1).
    - Only scale to 1080p or 60fps when explicitly instructed in the brief.
  - **Non-Mac hosts (e.g. Windows):** HyperFrames, FFmpeg and Kokoro may be absent. Use `studio.py validate`, `frame-review.py` and `studio.py build --dry-run`; never claim a render or loudness result that was not produced.

---

## 5. TTS & Narration Engine
- Do **not** call the legacy `/opt/homebrew/bin/kokoro-tts` script directly because it fails on `kokoro 0.9.x`'s generator return type.
- **ALWAYS** route project narration through `scripts/build-audio.py` (or `scripts/session-guard.py audio <slug>`) and single clips through `.claude/skills/voice-director/scripts/synth-and-measure.py` or `src/pipeline/tts.py`.
- **Host-Dependent Primary Provider (VoiceStudio `127.0.0.1:3900`):**
  - **8 GB Mac (`apple-silicon-8gb`):** VoiceStudio `mlx-audio` / `kokoro` (`mlx-community/Kokoro-82M-bf16`).
  - **16 GB Mac (`apple-silicon-16gb`):** VoiceStudio `mlx-audio` / `voxcpm2` (`mlx-community/VoxCPM2-8bit`) using `profile_id` and/or `instruct`.
- **Automatic Kokoro Fallback + Mandatory Notification:** If VoiceStudio is offline/unavailable, first try starting it by running `voicestudio voices list` in the terminal. If it remains unavailable (and `--no-fallback` is not set), synthesis falls back to local Python Kokoro (`src/pipeline/tts.py`), logs a `FALLBACK NOTICE`, writes `fallback_used: true` in `audio/timeline.json`, and agents must inform the user.
- **Audio Output:** 24 kHz 16-bit mono PCM WAV (resampled automatically if an engine emits 48 kHz).
- Always measure the synthesized audio's duration with `ffprobe` before coding keyframe timestamps in GSAP.
- Insert a 0.5s pause buffer (`pause.wav`) between scene audio clips to prevent abrupt speech transitions.
- Choose presets from `specs/voice-presets.json` (`technical-explainer`, `documentary`, `conversational`, `academic`, `storytelling`, `energetic`, `fitness`, `mythic`) and single voice IDs such as `am_michael`, `af_bella`, `bf_emma`, `bm_george`, `am_echo`, `am_onyx` (`am_adam` and blends are retired per `MGT-003` and `MGT-007`).
- Standard preset speeds range from **0.98x to 1.15x** (configurable via `--speed <float>` or `--voice-preset <id>`).

---

## 6. HyperFrames Coding Rules
- Ensure `data-width="1280"` and `data-height="720"` are set on `#root` (or `720×1280` for vertical reels, `1080×1080` for square).
- Set `data-fps="30"` and `data-duration="<seconds>"`.
- Standardize vertical canvas hierarchy: header group positioned at `top: 28px–32px`, diagram stage at `top: 145px–155px` (landscape) or vertical tiers (portrait).
- **Default Theme (Light Canvas, Warm & Contrasty Colors):** Use an off-white, warm ivory, or clean light canvas (`#FBFBFA` / `#F5F3EF` / `#F4EFE6`) by default, paired with rich, warm, vibrant, and punchy contrast accents (vermilion/terracotta, electric ultramarine, marigold amber, emerald, and charcoal typography). Light backgrounds must feel dynamic, colorful, and alive. Dark themes are strictly opt-in when requested.
- **Anti-Laziness & Visual Vitality Mandate (Zero Static Frames During Speech):**
  Narration must **NEVER** play over a frozen or static visual. When narration is active, the screen must visually evolve every 2 to 3 seconds:
  - **Multi-Beat Scene Structure:** A 15-second scene is NOT 1 visual beat; it is 3 to 5 micro-beats (anchor entrance → data development → complication/highlight → detail revelation → takeaway lock).
  - **Progressive Reveals:** Continuously reveal data, extend graph curves, increment counters, or step through timeline milestones as words are spoken.
  - **Kinetic Spoken Emphasis:** Spoken key terms must trigger instant visual feedback (highlight glow, weight shifts, callout arrows, badge stamps).
  - **Continuous Secondary Vitality:** Maintain subtle motion (signal pulses along curves, telemetry tickers, slow parallax drifts, particle streams).
- **Standard Layout & Motion Primitives (`src/studio/`):**
  - Use `Studio.comp.heroStage(parent, opts)` and `Studio.comp.splitStage(parent, opts)` instead of manual pixel-absolute containers to guarantee consistent $\ge 65\%$ stage occupancy and prevent empty voids.
  - Use `Studio.comp.monumentStat(parent, opts)` for large takeaway metrics ($>80\text{px}$ numbers, crisp labels).
  - Use `Studio.type.heroHeader(parent, opts)` to standardize hierarchy (`kicker` 14–16px, `title` 36–52px, `subtitle` 18–24px) passing WCAG AA contrast.
  - Use `Studio.type.formatCount(element, start, end, opts)` for live counter rolls.
  - Use `Studio.draw.chart.line/area(points, opts)` for smooth Catmull-Rom spline charting with auto-normalized points (`[x,y]` or `{x,y}`).
  - Use `Studio.draw.chart.gauge(parent, opts)` for circular/radial metrics and `Studio.draw.particleStream(parent, opts)` for directional liquidity/contagion particle flows.
  - Use `Studio.space.drift(target, opts)` to maintain continuous virtual camera motion (e.g. scale $1.0 \to 1.035$) during spoken explanations.
  - Use `Studio.transition(tl, type, outEl, inEl, atTime, opts)` for choreographing composable transitions (`crossfade`, `slide-left`, `slide-up`, `zoom-through`, `curtain`) with element continuity.
- Use synchronous cross-dissolves (`sceneTransition(outId, inId, atTime, fade=0.40)`) to eliminate black gaps.
- Use **GSAP 3** for timeline management. Always create the timeline with `{ paused: true }` and register it on `window.__timelines['root']`.
- **NEVER use `Math.random()` in composition scripts.** Use a seeded PRNG (such as `mulberry32`) to ensure deterministic rendering across frames.
- Run `hyperframes lint index.html` before executing renders.
- Use `hyperframes snapshot . --at <timestamps>` to visually review frames before or after rendering.

---

## 7. Multi-Track Audio-Video Assembly & External Footage
- Render video track without audio using HyperFrames with stdin redirected (`renders/visuals.mp4 < /dev/null`).
- External video clips (Veo / stock / 3D) must be ingested via `./scripts/ingest-asset.sh <file> [slug]`, which normalizes them to 1280×720 @ 30fps silent H.264 into `assets/generated/`.
- Multi-track mux audio with FFmpeg `amix`. `studio.py build` does this itself (`scripts/studio.py`, `mux:<format>` stage), then its `level:<format>` stage (`studio.py level-mux`) measures the mix and moves it to `loudness_target_lufs` with one constant gain plus a peak-only `alimiter` (never a single-pass `loudnorm`, which lifts the bed once narration stops). For a manual mux use the same chain. Every input is resampled to 48 kHz stereo first (otherwise the 24 kHz mono narration drags the mix down to 24 kHz mono), and `normalize=0` keeps the gains constant (the default `normalize=1` pumps the music up once narration ends). The `0.6` music gain assumes `bgm.wav` was levelled to sit 22 dB under the voice pre-mux (`bed_under_voice_db=22.0`, giving the `MGL-011` 24–28 LU post-mux gap); re-measure if it was not. With no background music, drop the `bgm.wav` input and its chain and use `amix=inputs=2`.
  ```bash
  # 3-track mux: narration + SFX + dim background music bed (end fade times follow the film length)
  ffmpeg -y \
    -i visuals.mp4 \
    -i narration-full.wav \
    -i sfx-track.wav \
    -i bgm.wav \
    -filter_complex "[1:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=1.0[a_voice];[2:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.85[a_sfx];[3:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.6,afade=t=out:st=28.5:d=1.5[a_bgm];[a_voice][a_sfx][a_bgm]amix=inputs=3:duration=longest:dropout_transition=2:normalize=0[aout]" \
    -map 0:v -map "[aout]" \
    -c:v copy -c:a aac -b:a 192k -shortest final.mp4
  ```
- Always execute `.claude/skills/video-assembler/scripts/run-qa-gates.sh` after assembly.
