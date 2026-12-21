# Prompt 01 — Initiate & Restyle `series-gym-advanced` + Write `SERIES-INSTRUCTIONS.md`

> **Run first** (before `prompt-02-ga01-ga10-preprod.md`).  
> **Host:** 8 GB Apple Silicon M2 (`apple-silicon-8gb`, safe `< 100 MB` RAM).  
> **Series path:** `projects/fitness/series-gym-advanced/` (`fitness / gym-advanced`, brand **Sinew**, mascot **Tibi**).  
> **Important:** `projects/fitness/series-gym-advanced/` ALREADY exists with `series.json` and 4 existing films (`hip-thrust-vs-squat`, `knees-past-toes`, `standing-vs-seated-calf`, `upper-body-workout`). **Overwrite the series-wide style spec and create `SERIES-INSTRUCTIONS.md`** — do **NOT** delete the 4 existing project folders!

---

## 0. Read First
1. `docs/motion-graphics-principles.md` (`MGL-001`–`MGL-013`) and `docs/motion-graphics-technical-reference.md` (`MGT-001`–`MGT-014`).
2. `projects/fitness/series-gym-exercises/SERIES-INSTRUCTIONS.md` (structure template — match its rigor, while creating a **distinct** look/palette/BGM/camera/caption identity!).
3. `projects/fitness/series-gym-101/series-learning.md` (lessons not to repeat: no boxes, no wrong bone lookups like `'pelvis'`, no auto-makeup BGM bugs, no freezes >= 2 s).
4. `projects/fitness/series-gym-advanced/series.json` and `projects/fitness/module.json`.
5. `src/studio/styles/sinew-lab.css`, `specs/caption-presets.json`, `specs/series-spec.json`, `specs/video-types.json`, `assets/audio/bgm/catalog.json`.
6. `.claude/skills/kit-release/SKILL.md` (required if you add a shared CSS variant or caption preset in `src/studio/`!).

---

## 1. Locked Series Identity (Distinct From `gym-101` & `gym-exercises`)

Adopt and codify this **exact** overwritten style inside `SERIES-INSTRUCTIONS.md` and `series.json` (and shared runtime tokens where needed):

| Axis | `series-gym-101` (closing) | `series-gym-exercises` (sibling) | **`series-gym-advanced` (NEW LOCK)** |
|---|---|---|---|
| **Format & Length** | Landscape `1280×720`, `60–180 s` | Portrait `720×1280`, `30–50 s` | **Portrait `720×1280` (`9:16`), `30 s – 3 min` (`short` or `mid` per topic depth — never `long` for new films!)** |
| **Background (Light!)** | Dark obsidian (`#0C1019`) | Warm off-white lab paper (`#F6F3EC`) | **Cool Alabaster-Slate (`#F2F5F8`)** (`--ga-paper: #F2F5F8`, `--ga-plane: #E5EBF2`, `--ga-rule: #CDD6E2`) |
| **Primary / Secondary Ink** | `#F4F6FB` / `#A8B3CC` | `#1B1D29` / `#4A4E60` | **`#111827` (`16.21:1` AAA vs `#F2F5F8`)** / **`#3E4C5E` (`8.00:1` AAA)** |
| **Vibrant Series Accent** | Marigold `#FFB224` | Crimson-coral `#C2381F` | **Electric Teal `#00756D` (`5.10:1` AA on `#F2F5F8`!)** — crisp, cool, electric, unmistakable against both `#C2381F` crimson (`gym-exercises`) and `#FFB224` marigold (`gym-101`), and pops cleanly beside Cobalt Tibi `#2A4FD8` + Coral prime muscle `#F2553D`! *(Graphic-only fills/strokes may use brighter `#0D9488` / `#14B8A6` — NEVER as text on light paper! Warning/fatigue contrast bar ONLY: Signal Orange `#C2410C` at `4.73:1` AA.)* |
| **Skin Effort Colors (Tibi ONLY)** | Coral / Marigold / Pale Cobalt | Coral / Marigold / Pale Cobalt | Coral prime `#F2553D` · Marigold helper `#FFB224` (skin only, NEVER text!) · Pale cobalt stabilizer `#8CAEFA` |
| **Text & Overlay Rule (`MGL-012`)** | Bare text, ghosted numerals | Bare text, ultra-minimal | **Sharp bare text — ZERO boxes, ZERO outlines, ZERO fills, ZERO borders, ZERO pills, ZERO drop shadows, ZERO formal slide notations** (`"PART 1/5"`, `"KEY TAKEAWAY"`, `"MYTH #1"`). Pure high-contrast ink directly on clean `#F2F5F8` space! |
| **Typography & Sharp Captions** | `Inter 700`, `#FFB224` | `Inter 300`, `#C2381F` (`sharp-thin`) | **Display:** `Outfit 500–600` (crisp tight `-0.025em` tracking — bolder & punchier than `gym-exercises`'s `300`, zero slab blocks!). **Body/Labels:** `Inter 400–500` (sharp, legible on phones). **Mono/Data/Sources:** `JetBrains Mono 500`. **Captions (new shared preset `sharp-teal`!):** `Inter 400` sentence case, `6.2u` (`44–45 px` on `720×1280`), NO box/outline/fill/shadow, `#3E4C5E` inactive (`8.00:1` AAA), **`#00756D` Electric Teal spoken-word highlight (`5.10:1` AA)** (pure crisp color switch, `1–3` words `short` / `2–4` words `mid` per cue, max 2 lines, `lower` default / `upper` when floor/props crowd bottom third). *(All three font families — `Outfit`, `Inter`, `JetBrains Mono` — are locally bundled in `sinew-lab` per `MGT-001`!)* |
| **Environment / Gym Design** | Dark obsidian corridor | Bare floor hairline grid | **Architectural Minimal Light Gym Studio:** Cool alabaster-slate floor & subtle low-contrast studio wall panels (`#E5EBF2` / `#CDD6E2`), **a few restrained, realistic background gym props** (minimal steel squat rack silhouette, dumbbell rack, flat/adjustable bench, cable column, stacked bumper plates — rendered clean, sharp, low-contrast & matte behind the action so depth reads immediately WITHOUT cluttering or obscuring Tibi!) + **detailed, anatomically accurate main 3D Tibi figure activity** (real biomechanics, grounded feet/bench contacts, unoccluded working muscles, paired fault/comparison silhouettes!). |
| **Camera & Animation Language** | Corridor glides | 1 opening move + calm profile | **Faster, longer, multi-stage camera choreography:** dynamic push-ins, sweeping 3/4 orbits, crane/elevation drops, lateral tracking shots, rapid whip-pan pivots between gym action and data beats, pullback reveals (zero static holds `>= 2 s`, continuous linear close orbit — never `sine.inOut` end-card freezes!). **Motion-graphic techniques:** dual-curve racing charts, RIR/velocity gauges, ATP/PCr battery bars, torque/lever moment-arm arrows, split-screen before/after rigs, hairline timelines, kinetic split-mask titles, ghosted silhouette trails — all razor-sharp, thin, **unboxed**! |
| **BGM (Distinct From Siblings!)** | `menu-playful` (`48 s`) | `upbeat-loop` (`57.64 s`) | **`pinecone-ambient`** (`assets/audio/bgm/electronic/pinecone-ambient.wav`, `evanjones4`, **CC0 1.0**, **`109.97 s`**, cerebral analytical electronic ambient — crossfaded seamlessly via `qsin` for `120–180 s` clips! Mixed `24–28 LU` below speech post-mux per `MGL-011`, `bed_under_voice_db=22.0` + `volume=0.6`, `48 kHz` stereo, `amix normalize=0`, pure constant linear gain, `alimiter=limit=-1.6dB:level=disabled`, `fade_out=1.8`). *Flag for human listen + Earshot check on 16 GB host before Video #1!* |
| **Voice** | `voxcpm2` `demo0001` | `voxcpm2` `demo0001` `podcast` | **VoiceStudio `mlx-audio/voxcpm2`, `profile_id="demo0001"`, `effect_preset="podcast"`, `voice_preset="fitness"`, `allow_fallback: false`** (synthesized on 16 GB host only!). Speed `1.04–1.10` with deliberate `slow` (`0.93–0.96`) beats on dense graphs/mechanisms (`MGL-003`)! |
| **Language** | Plain `"you"` (`MGL-013`) | Plain `"you"` (`MGL-013`) | **Accessible intermediate-friendly coaching (`"you"` / `"your"`):** top-tier real science explained clearly on first listen! When an advanced concept IS the topic (e.g., *Reps in Reserve*, *Stimulus-to-Fatigue Ratio*, *phosphocreatine*), introduce it in **plain everyday words first** (`"reps left in the tank"`, `"growth-per-cost"`, `"fast muscle battery"`), define it simply on screen, and avoid gratuitous clinical muscle names (`gastrocnemius`, `rectus femoris`, `pectoralis major`, etc.). |

---

## 2. Exact Deliverables for Prompt 01

1. **Add shared `sharp-teal` caption preset (and optional `sinew-lab` `[data-variant="cool-alabaster"]` token override if helpful) in canonical `src/studio/`:**
   - Edit `specs/caption-presets.json` -> add `"sharp-teal"` (`Inter 400`, sentence case, `size_u`: `{portrait: 6.2, landscape: 4.3, square: 4.8}`, `plate: "none"`, `outline: false`, `highlight: "color"`, `enter: "fade"`, `pop: 0`).
   - Mirror exact matching CSS tokens in `src/studio/studio-base.css` (zero box, zero outline, zero fill, zero shadow, `#3E4C5E` base, `#00756D` spoken-word highlight — run `tests/test-short-form.py` so CSS/spec never drift!).
   - Keep `sinew-lab.css` default (`#F6F3EC`) and `[data-theme="dark"]` (`#0C1019`) intact so `gym-101` and `gym-exercises` are **100% unaffected**! Add optional `#root[data-series="gym-advanced"]` (or `#root[data-theme="light-cool"]`) tokens (`#F2F5F8` paper, `#E5EBF2` plane, `#CDD6E2` rule, `#111827` ink, `#3E4C5E` ink-2, `#00756D` accent/caption-hl, `#C2410C` warning-signal) in `src/studio/styles/sinew-lab.css`.
   - Follow `.claude/skills/kit-release/SKILL.md`: bump `Studio.version` in `src/studio/studio-core.js` (note: check current version first — if `temp-prompt-21-12-2026.md` already bumped it, bump the next patch/minor cleanly!), update `catalogue/data/shared/studio-runtime.json`, verify `python3.12 tests/test-short-form.py` / `workspace-governance.py`, and run `python3.12 scripts/studio.py upgrade --all` ONLY if safe (check `session-guard.py status` first!).

2. **Overwrite `projects/fitness/series-gym-advanced/series.json`** (validate against `specs/series-spec.json`):
   - Keep `"slug": "gym-advanced"`, `"module": "fitness"`, `"kind": "collection"`, `"categories": ["fitness", "science"]`, `"style": "sinew-lab"`.
   - Update `"description"` to reflect the new `30 s – 3 min` portrait advanced training mechanics & evidence-graded debate series on cool alabaster-slate `#F2F5F8` with electric teal `#00756D` accent and light minimal gym studio environment.
   - Preserve the 4 existing member entries honestly AND explicitly tag their legacy style migration status in `SERIES-INSTRUCTIONS.md` (`hip-thrust-vs-squat` 45.8 s, `knees-past-toes` 52.6 s, `standing-vs-seated-calf` 50.2 s, `upper-body-workout` 316.2 s — note `upper-body-workout` exceeds the new 3-min portrait ceiling and stays archived/grandfathered as a legacy long-form special unless owner decides to re-scope it!).

3. **Update `projects/fitness/module.json`** description for `gym-advanced` if needed (keep valid against `specs/module-spec.json`), and validate:
   ```bash
   python3.12 scripts/studio.py module validate fitness
   python3.12 scripts/studio.py series validate fitness/gym-advanced
   ```

4. **Create `projects/fitness/series-gym-advanced/SERIES-INSTRUCTIONS.md`** covering:
   - §1 Series identity vs `gym-101` & `gym-exercises` (full comparison table).
   - §2 Locked common elements (portrait `720×1280 @ 30 fps`, **`30 s – 3 min` flexible duration** mapped to `short` `20–60 s` vs `mid` `60–180 s`, safe zones, frame 0 live rule, `#F2F5F8` cool alabaster-slate + `#00756D` electric teal AA/AAA palette, zero-box `MGL-012` sharp typography, `sharp-teal` captions, light minimal gym studio with restrained real-life props, `pinecone-ambient` BGM at `24–28 LU` below speech, VoiceStudio `voxcpm2` `demo0001` `podcast`, plain-first scientific explanation & `MGL-010` integrity + general-education line).
   - §3 Variable elements & **faster/longer camera & animation grammar** (multi-stage camera choreographies, motion-graphic toolkit table for advanced concepts: dual-curve charts, RIR/velocity meters, ATP/PCr battery gauges, Banister fitness–fatigue curves, SFR balance scales, sarcomere/tension overlays, split-screen rig comparisons — rotated across consecutive videos!).
   - §4 Standard Beat Blueprints for BOTH `short` (`30–60 s`) and `mid` (`60–180 s`, including mandatory re-hooks every `35–45 s` in portrait per `short-form` / `mid-form`!).
   - §5 Production lifecycle, `HITL-1`–`HITL-5` gates, and `8 GB` vs `16 GB` split.
   - §6 Migration / overwrite table for the 4 pre-existing films (`hip-thrust-vs-squat`, `knees-past-toes`, `standing-vs-seated-calf`, `upper-body-workout`) — explicitly noting which 3 fit `30 s – 3 min` restyling vs `upper-body-workout` (`316.2 s`).
   - §7 Open pre-production checks (human listen + Earshot verification on `pinecone-ambient`, owner visual sign-off on light gym studio background prop density, `Studio.version` + `sharp-teal` preset confirmation).

5. **Run verification:**
   - `python3.12 scripts/studio.py series validate fitness/gym-advanced`
   - `python3.12 scripts/studio.py module validate fitness`
   - `python3.12 scripts/workspace-governance.py`
   - `python3.12 tests/test-short-form.py` (verifies `caption-presets.json` <-> `studio-base.css` match!).
