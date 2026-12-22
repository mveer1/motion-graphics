---
name: studio-orchestrator
description: End-to-end production orchestrator for Motion Lab studio films (explainers, fitness, mythic tales, promos, kinetic type). Guides the AI agent through all 4 phases, domain/form routing, specialist subagents, HyperFrames/sound/QA tools, hardware locks, Human-in-the-Loop (HITL) checkpoints (with optional `automate` mode defaulting to `false`), and focus-only effort allocation without phase time limits. [DRAFT - under iterative review]
version: 0.2.0-draft
---

# Studio Orchestrator (Draft Workflow)

> **Draft Status (`experimental`):** This orchestrator defines the unified end-to-end workflow, **5 Human-in-the-Loop (HITL) checkpoints**, an **`automate` flag (default `false`)**, and **focus-only effort allocation (no phase/task time limits)**. Refine gates, autonomy rules, or domain defaults here before promoting to `approved`.

Use this skill whenever the user starts from a broad creative prompt (e.g. `"create a video showcasing chest workouts"`, `"explain how B-trees work"`, `"make a reel on the churning of the ocean"`). Your job is **orchestration, domain routing, creative judgment, and HITL alignment** — never improvising around the studio lifecycle or writing prose/scenes solo where specialist subagents or deterministic CLI tools belong.

---

## 0. Mandatory Session Priming (Do First)

Before scaffolding or authoring:
1. Read [`docs/motion-graphics-principles.md`](../../../docs/motion-graphics-principles.md) (every `MGL-*` entry) and [`docs/motion-graphics-technical-reference.md`](../../../docs/motion-graphics-technical-reference.md) (every `MGT-*` entry).
2. Check host baseline and active locks:
   - `python3 scripts/studio.py doctor` (`apple-silicon-8gb` vs `apple-silicon-16gb`; override via `MOTION_LAB_HOST_PROFILE`).
   - Check `.locks/` (`parallel-session`): authoring may run concurrently across sessions, but heavy jobs (TTS, Whisper captions, HyperFrames renders, Blender plates, frame snapshots) strictly queue under the single host lock.
3. Resolve execution mode and time-limit invariant:
   - **`automate` flag (boolean, default `false`):**
     - Set `automate = true` when the user explicitly provides `automate: true` / `automate=true` / `automate flag true` / `--automate`, or uses the word `"automate"` as a workflow directive (e.g., *"automate this video"*, *"run with automate"*).
     - Keep `automate = false` when negated (*"don't automate"*, *"automate=false"*) or when `"automate"` refers solely to the film's subject matter (e.g., *"explain how to automate deployments"*); if ambiguous, confirm with the user or default to `false`.
     - **Schema-safe persistence:** Do **not** add an unschema'd `"automate"` field to `brief.json` or `project.json` (`specs/brief-spec.json` and `specs/video-spec.json` enforce `"additionalProperties": false`). Record `Execution mode: automate=true|false` and every autonomous HITL resolution in `qa/production-report.md` (plus `qa/story-review.json` notes and `bakeoff.json` `decided_by`).
   - **No Execution Time Limits (`Focus-Only`):** Never impose, suggest, or optimize for wall-clock execution limits or lower-side completion targets on any phase or task (e.g., never aim to *"complete under 3 minutes"*). Only the finished film's runtime is bounded (`specs/video-types.json`); AI reasoning depth and render duration are unconstrained.

---

## 1. Domain & Form Intake (Before Phase 1)

Classify the prompt into its domain pack and video form **before** picking a generic template:

| Prompt Signal | Domain Entry Skill | Planner / Scaffold Command | Default Style & Voice |
| --- | --- | --- | --- |
| Fitness, gym, workouts, chest/leg/arm exercises, running, biomechanics, muscles, physiology | **`fitness`** (`specs/fitness-spec.json`) | `python3 scripts/fitness.py plan "<topic>" [--type short\|mid\|long]` -> `python3 scripts/fitness.py new <slug> --topic "<topic>" --type <form>` | `body-lab` / `sinew-lab`, `sinew-coach`, `voice_preset: "fitness"` (host default per `specs/host-profiles.json`: VoxCPM2 `demo0001` on 16 GB, Kokoro `am_michael` on 8 GB; a series may lock one) |
| Myths, legends, deities, Hindu epics/Puranas, Jain, Buddhist, Greek, Roman, Norse | **`mythic-tales`** (+ **`mythic-figure-designer`** if hero/weapon/aura missing) | `python3 scripts/myth-sources.py` + style `mythic-tale` | `mythic-paper` / `shadow-lantern` / `painted-folio` / `carved-relief` |
| Tech, science, explainer, product UI, kinetic typography, documentary | General Studio (`specs/video-types.json`, `specs/categories.json`) | `python3 scripts/motion-catalogue.py list` -> `python3 scripts/studio.py new <slug> --template <id>` | `editorial-light` default (light canvas, `AGENTS.md` section 6; dark themes opt-in only) |

Pick the video form playbook cleanly: **`short-form`** (`20–60 s`, `45 s` target, portrait default), **`mid-form`** (`60–180 s`, portrait or landscape), or **`long-form`** (`5–12 min`, landscape, `chapters`, segmented render).

### Module & Series Placement
When scaffolding into an organized module (`projects/<module>/module.json`, `specs/module-spec.json`) or series (`projects/<module>/series-<slug>/series.json`, `specs/series-spec.json`), pass `--module <mod>` (standalone video) or `--series <module>/<slug>` (series member) to `studio.py new` (or move/register via `studio.py module add-video` / `studio.py series add`):
- **`fitness` (`projects/fitness/module.json`):** series folders `series-gym-101` (slug `gym-101`: muscle-group guides & rankings), `series-gym-advanced` (`gym-advanced`: tips, myths, comparisons, routines), `series-running` (`running`), `series-anatomy` (`anatomy`); standalone videos directly under `projects/fitness/`.
- **`mythology` (`projects/mythology/module.json`, titled "Mythical"):** standalone videos directly under `projects/mythology/` (and series once added).
- If the prompt belongs to a new domain family without a module yet, ask or check with `python3 scripts/studio.py module list` before creating one. `studio.py` resolves project slugs across flat, category, module-standalone, and module+series paths automatically.

---

## 2. Four-Phase Lifecycle with Human-in-the-Loop (HITL) Gates

Execute phases **strictly in order**. When a later gate discovers an upstream flaw, route the fix back to the owning phase instead of patching downstream (`MGL-008`).

- **When `automate = false` (default):** Pause and obtain user input/confirmation at checkpoints (`HITL-1`–`HITL-5`), except `HITL-1` does not wait if the video form (`short` / `mid` / `long`) is already given in the input.
- **When `automate = true`:** Bypass all HITL pauses (`HITL-1`–`HITL-5`) under the owner's automate exception in `MGL-001` and `MGL-009`, and make the strongest principle-backed decision at each gate using [`docs/motion-graphics-principles.md`](../../../docs/motion-graphics-principles.md), [`docs/motion-graphics-technical-reference.md`](../../../docs/motion-graphics-technical-reference.md), domain rules, and `specs/video-types.json`. Log every autonomous choice in `qa/production-report.md`. When invoking `story-writer` or `creative-director`, explicitly pass `automate=true` so they still generate all required options (3 distinct hooks, distinct bake-off profiles) and record the principle-grounded choice without stalling for user selection. Never skip quality gates or cut depth to go faster.

### Phase 1 — Brief & Evidence Dossier
1. Fill `brief.json` completely (`specs/brief-spec.json`): objective, audience, `deliverables.video_type` + `duration_sec`, requested `formats` (only ask for formats actually desired), `voice.personality` (`specs/personalities.json`), and 1–3 distinct `creative_directions`.
2. Run `python3 scripts/motion-catalogue.py recommend --brief <project_dir>/brief.json` (where `<project_dir>` is `projects/<module>/series-<slug>/<project>`, `projects/<module>/<project>`, or `projects/<category>/<slug>`) to inspect matching techniques, components, and reference precedents (principles only; never copy logos/characters/footage).
3. Confirm module/series manifest registration (`studio.py module validate` / `studio.py series validate` when inside a module or series).
4. If `brief.research.required` is true (always true for factual/fitness films), delegate to **`technical-researcher`**:
   - Author `research.json` + `research.md` and pass `python3 scripts/validate-research.py <project_dir>/research.json`.
   - For fitness topics, also verify sources via Europe PMC / publishers into `research/dossier.json` and pass `python3 scripts/fitness.py dossier <slug>`.
   - **Rule (`MGL-010`):** Zero fabricated studies, citations, counts, or "activation percentages". Every number needs a real source + range/dispute.

> **HITL-1 — Scope, Form & Evidence Boundary Check**
> If the video form (`short` / `mid` / `long`) is **not** given in the input, pause before writing story scenes and confirm with the user:
> - Chosen form & duration (`short` / `mid` / `long`), aspect format(s), and domain pillar.
> - Narrowed focus (for broad prompts like `"chest workouts"`: single-lift biomechanics deep-dive vs. multi-exercise comparison across compound/isolation angles).
> - Research disputes, evidence limits (`do_not_claim`), and explicit scope exclusions.
>
> *If the video form is already given in the input (even when `automate=false`):* Do not wait at `HITL-1` — narrow focus to fit the given form's complexity budget (`specs/video-types.json`, `MGL-009`), lock `do_not_claim` and scope exclusions from verified research (`MGL-010`), log them in `brief.json` / `qa/production-report.md`, and proceed directly to Phase 2 (where `HITL-2`/`HITL-3` still confirm hook, look, and blueprint when `automate=false`).
>
> *If `automate=true`:* Always skip waiting at `HITL-1`. Choose `video_type`, `formats`, and domain pillar from prompt scope vs. `specs/video-types.json` complexity budgets (`MGL-009`: never cram multiple mechanisms/studies into `short`); pick the `selected_direction` in `brief.json` that keeps the hero visual primary without crowding (`MGL-002`, `MGL-005`); and lock `do_not_claim` and scope exclusions directly from verified `research.json` / `research/dossier.json` (`MGL-010`). Log the rationale in `qa/production-report.md`.

### Phase 2 — Story, Hooks, Direction & Style Bake-Off
1. **Mandatory Subagent Delegation (`AGENTS.md` section 1, step 4):** Invoke the **`story-writer`** subagent (`.claude/agents/story-writer.md` + `.claude/skills/story-writer/SKILL.md` + form skill + `docs/personality-and-hooks.md` + `docs/shot-grammar.md` + `docs/explanation-devices.md`). Do not author `storyboard.json` or `src/narration.json` solo.
   - Produce: `beatmap.json`, `storyboard.json` (each scene has `why`, `pace`, `shot` archetype/size/camera/subject/character, `device`, `caption_lane`, `capabilities`), 3 genuinely distinct **hook directions** with concrete `visual_hook` (`MGL-001`), a resonant/magical ending (`MGL-006`), claim-ID links per sentence, and `src/narration.json`.
   - Loop any missing facts back to `technical-researcher` via `research_requests` in `qa/story-review.json`.
2. **Design Profile & Bake-Off:** Invoke **`creative-director`** (`specs/creative-intelligence-guide.md`) and run `scripts/bakeoff.py` on the anchor beat to validate visual direction and palette hierarchy.

> **HITL-2 — Hook & Direction Selection (`MGL-001`)**
> Present the **3 hook directions** (spoken line + opening visual event + curiosity mechanism) and anchor bake-off style option so the user chooses the creative hook and look before locking the blueprint.
>
> *If `automate=true`:* Do not pause. Still require `story-writer` to author all **3 genuinely distinct hook directions** + `visual_hook` (`MGL-001`) and still run `creative-director` + `scripts/bakeoff.py` (`distinct: true`). Select the strongest hook passing Truth/Pull/Clear (`MGL-001`), record all options and `hook.chosen_why` in `qa/story-review.json`, and run `bakeoff.py decide --by creative-director-agent` citing visual inspection of `bakeoff/sheet.png` (`MGL-002`, `MGL-005`, `MGL-012`).

3. Finalize `qa/story-review.json` (`"verdict": "complete"`). Record any deliberate continuity/corridor `MGL-005` `waivers` so `direction.py` leads are tracked transparently.

> **HITL-3 — Pre-Implementation Blueprint Sign-Off (`MGL-009`)**
> Present a concise visual/narrative blueprint (scope, target length/formats, scene-by-scene beat summary + camera/device plan, personality, cover/packaging framing) and obtain approval **before** running speech synthesis or coding scenes.
>
> *If `automate=true`:* Do not pause. Enforce `qa/story-review.json` `"verdict": "complete"`, verify `MGL-008` learnings (`docs/motion-graphics-principles.md` + `story-writer/references/lessons.md`) were applied, verify `studio.py validate/script/style check/direction` pass cleanly, verify `MGL-003` pace map + `MGL-006` ending + `MGL-012` unboxed typography + `MGL-013` plain language (beginner films), and record the blueprint summary in `qa/production-report.md` before starting Phase 3.

### Phase 3 — Serialized Audio, Visual Engineering & Sound
*(Never parallelize visuals timing against unmeasured audio: run 3a -> 3b/3c -> 3d -> 3e in sequence.)*

#### Step 3a — Voice, Timed Speech & Word Captions (Host Lock)
1. Use **`voice-director`** (`specs/voice-presets.json`, `specs/host-profiles.json`: `8 GB -> kokoro`, `16 GB -> voxcpm2`), phonetic respellings (`captions.js` display vs spoken), and natural breathing pacing.
2. Run `scripts/build-audio.py`. It checks the VoiceStudio API (`http://127.0.0.1:3900`) and, if offline, automatically tries starting it with `voicestudio voices list` (waiting for `GET /health` to return `ok`). Local Kokoro TTS fallback should only be used if VoiceStudio fails to start (or errors during synthesis); whenever `fallback_used: true` in `audio/timeline.json`, **explicitly inform the user**.
3. Run `python3 scripts/studio.py captions <slug> --timing words` (**`caption-designer`**, `docs/caption-design.md`) and `python3 scripts/beatmap.py storyboard <slug>` to re-derive exact timestamps from measured speech (never with `--force` after story sign-off, `MGT-005`).

#### Step 3b — Per-Scene Render Engine Decision (`visual-director`)
Invoke the **`visual-director`** subagent (`scripts/visual-director.py`, `specs/visual-engines.json`, `docs/visual-engines.md`) to assign each scene its optimal engine:
- **HyperFrames DOM/SVG/GSAP** (default: typography, HUDs, charts, timelines, 2D Tibi `K.sculpt`).
- **In-Page Three.js** (`T3` / `fitness-animation` / `fitness-anatomy` / `references/motion-3d.md` for lifts requiring free cameras, depth, or orbit checks; run `rig3d-check` & `anatomy3d-check`; never mix 2D and 3D Tibi in one frame).
- **Blender Plates** (`visual-plan.json` for light transport, fog, fluids, physics; locked execution; zero baked typography).

#### Step 3c — Composition, Motion Craft & Adaptation Guardrails
1. Author `src/index.html` using **`motion-graphics-designer`** + **`motion-library-guide`** (`python3 scripts/motion-catalogue.py search`):
   - Size exclusively with `--u`, `--safe-*`, `Studio.pick`, and `#root[data-format]` rules.
   - Anchor beats strictly via `Studio.cues.fromWords(...)` (check exact timestamps via `python3 scripts/studio.py words <slug> ...`).
   - Use `Studio.space.shot` / `Studio.space.hold` and meaningful `Studio.transition(...)` presets (`docs/shot-grammar.md`).
   - Apply domain craft skills as needed: `fitness-animation` + `fitness-anatomy` (one-skin architecture, phase machines, exercise cards/HUDs), `collage-design`, `algorithmic-art`, `mythic-figure-designer`.
   - Polish timing and curves with **`motion-director`** and **`kinetic-typography`** / **`motion-design`** / **`epic-design`** / **`gsap-*`**.
2. **HyperFrames Adapter Guardrail (Strict):** Never copy web-only constructs from vendored skills (`motion-design`, `epic-design`, `kinetic-typography`, `gsap-scrolltrigger`) into HyperFrames:
   - **Ban:** CSS `@keyframes`, `ScrollTrigger`, `scrub`, `IntersectionObserver`, `vh`/`vw`, external CDN `<script>` tags, `requestAnimationFrame`, `setInterval`/`setTimeout`, `Math.random()`, or `prefers-reduced-motion` branches hiding frame 0.
   - **Require:** paused master GSAP timeline in `Studio.build`, explicit `.fromTo(..., {immediateRender: ...})`, deterministic PRNG, vendored `_studio/` libraries, and **Anti-Laziness Mandate** (zero static holds under speaking narration).

#### Step 3d — Sound Design & Music Bed
1. Author a zero-vocal themed background music bed via **`bg-music`** (levelled to sit `24–28 LU` below speech in the final mix, `MGL-011`; exact duration, crossfade-matched).
2. Extract animation cue timestamps (`from_hyperframes.py`), author subtle tactile foley & domain sounds via **`real-sfx`** (+ `.claude/skills/fitness/scripts/sinew_sound.py` for Sinew films), avoiding transition whooshes on educational dissolves.
3. Verify loudness, clipping, spectral headroom, and beat alignment numerically using **`earshot`** / `scripts/sfx-openverse.py`.

#### Step 3e — Pre-Render Deterministic & Visual Gates
Run all checks and inspect outputs with your own eyes:
- `python3 scripts/studio.py validate <slug>` (plus `studio.py module validate` and `studio.py series validate` when inside a module/series)
- `python3 scripts/studio.py script <slug>` (verify pacing density + `>2 s` static narration gaps)
- `python3 scripts/studio.py direction <slug>`
- `python3 scripts/motion-qa.py composition` / `project` (updates `qa/motion/tweens.json`)
- Domain checks: `python3 scripts/fitness.py check`, `node scripts/rig3d-check.js ...`, `node scripts/anatomy3d-check.js ...`, `python3 scripts/fitness-animatic.py <slug>`
- Visual inspection under host lock: `hyperframes lint`, `python3 scripts/frame-review.py <slug> --fonts google` — inspect every contact sheet!

> **HITL-4 — Pre-Render Contact Sheet & Motion Gate**
> Present generated `frame-review.py` contact sheets (and animatic stills for fitness), `studio.py script` pacing summary, and any open `direction`/`motion-qa` leads. (Mandatory before committing multi-minute 3D/Blender renders or whenever QA flags remain; user may fast-track low-risk 2D revisions.)
>
> *If `automate=true`:* Do not pause. Run every deterministic check above and inspect every `frame-review.py` contact sheet and animatic still by eye (`MGL-007`). If any overlap, clipping, safe-zone collision, unreadable caption, `>2 s` static narration gap (`MGL-004`), or boxed slide clutter (`MGL-012`) appears, route the fix back to its owning phase and re-verify before calling `studio.py build`.

### Phase 4 — Final Render, Critique Cluster, Human Listen & Learning
1. **Final Render (`video-assembler`):** Execute `python3 scripts/studio.py build <slug>` (takes single host lock, applies `hostprofile.py`, chunks >180 s via `render-segments.py`, muxes 3-track audio, exports cover still + `poster.jpg`, runs 5 automated QA gates). Visually inspect extracted final frames (`ffmpeg` stills).
2. **Holistic Review (`media-critic` + Domain QA):**
   - Run **`media-critic`** (`video-critic`, `audio-critic`, `narration-critic` -> `qa/media-review/media-review.json`).
   - Run domain rubric: **`fitness-qa`** (`fitness-qa.py`, `fitness-gates.py`, `studio.py review <slug>`, `fitness.py review <slug>` -> critical science/anatomy/biomechanics issues auto-fail).
   - Route every discovered defect back to the owning phase and re-verify.

> **HITL-5 — Final Audio Listen, Fact & Release Sign-Off (`MGL-007`, `MGL-010`)**
> AI agents cannot hear audio quality, pronunciation edge cases, breath naturalness, or SFX/BGM clarity. Deliver rendered MP4s (`landscape`/`portrait`/`square`) to the user for live listening and final accuracy verification, plus mandatory human sign-off (`qa/fitness-signoff.json` G1 & G3 for fitness releases).
>
> *If `automate=true`:* Do not pause before finishing Phase 4. Visually inspect extracted final frames (`MGL-007`), run `media-critic`, `fitness-qa.py`, `fitness-gates.py`, and `earshot` loudness/sync audits (`MGL-011`, `MGT-006`), score `qa/creative-review.json` (`reviewer: "studio-orchestrator (automate)"` with frame evidence), fix and re-render any discovered defect, then complete step 3 (`fitness-publish`, `story-writer retro`, `motion-graphics-learning`, `qa/production-report.md`). **Hard `MGL-010` Guard:** Never fabricate human accuracy approval or write `qa/fitness-signoff.json`; let `fitness-gates.py` report G1/G3 as `awaiting-human-signoff` and list the pending post-hoc audio listen and G1/G3 human verification items in `qa/production-report.md` and the final delivery summary.

3. **Compound Learning & Publishing:**
   - Run domain publishing: **`fitness-publish`** (titles, chapters, references, trimmed standalone clips).
   - Run `story-writer retro <slug>` to update `.claude/skills/story-writer/references/lessons.md`.
   - Run **`motion-graphics-learning`** on `qa/media-review/media-review.json` to refine `docs/motion-graphics-principles.md` (`MGL-*`).
   - Write `qa/production-report.md`, verify `workspace-governance.py` (including Gate 8 module/series drift checks), refresh `out/catalogue.html` via `python3 scripts/build-catalogue.py`, and close with **`session-summary`**.

---

## 3. Where the AI Should Focus Effort (Focus Allocation Guide)

**No Execution Time Limits / No Lower-Side Shortcuts:** Never set, suggest, or optimize for phase or task wall-clock completion limits (never aim to *"complete under 3 minutes"* or rush any stage). This table governs **where to invest reasoning depth vs. delegate to deterministic scripts**, never execution speed. Render and reasoning duration are unconstrained; never cut visual density, skip frame/contact-sheet inspection (`MGL-007`), or abbreviate research/story craft to finish faster.

Spend heavy reasoning tokens only where LLM judgment creates irreplaceable quality; delegate verification and plumbing to workspace scripts:

| Priority | Where to Focus Deep AI Effort | Why / Failure Mode Prevented | Delegate Instead To (Save Context) |
| --- | --- | --- | --- |
| **1 (Critical)** | **Visual storytelling & explanation design** (`story-writer`, 3 hooks, `visual_hook`, `device` fit, beat-by-beat visual change) | Slideshows, lecturing narration with decor visuals, weak openings (`MGL-001`, `MGL-002`, `MGL-004`) | `studio.py validate`, `beatmap.py` |
| **2 (High)** | **Domain science, anatomy & biomechanics** (`technical-researcher`, `fitness-animation`, `fitness-anatomy`, camera framing per exercise) | Fabricated numbers/`%`, wrong joint paths, glued-on muscle overlays, occluding props (`MGL-010`) | `fitness.py dossier`, `rig3d-check`, `anatomy3d-check` |
| **3 (High)** | **Word-locked motion choreography & spatial framing** (`motion-graphics-designer`, `motion-director`, cross-format `--u` / `--safe-*`) | Safe-zone collisions on 9:16, narration running over idle visuals, non-deterministic tweens | `Studio.cues.fromWords`, `motion-qa.py`, `K.captionLane` |
| **4 (Medium-High)** | **Inspecting rendered stills & criticizing defects honestly** (`frame-review.py`, `media-critic`, owning-phase triage) | Shipping broken overlaps or audio bleed because automated exit codes were green | `run-qa-gates.sh`, `earshot measure` |
| **5 (Low / Delegate)** | **TTS plumbing, captions alignment, FFmpeg muxing, locks & metadata** | Wasting context hand-coding FFmpeg filters or SRT math | `build-audio.py`, `studio.py captions/build`, `hostprofile.py`, `session-guard.py` |
