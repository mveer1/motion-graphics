# Gym Advanced — Series Production Instructions

> Series path: `projects/fitness/series-gym-advanced/`  
> Module: `fitness` · Brand: **Sinew** (mascot **Tibi**) · Style system: **`sinew-lab` (`data-series="gym-advanced"` / `data-theme="light-cool"`)**  
> Scope: Portrait **`30 s – 3 min`** (`short` `20–60 s` or `mid` `60–180 s`) intermediate-to-advanced training mechanics, fatigue management, biomechanics, and evidence-graded debates.  
> Status: **Restyled & locked (`Studio.version` `1.20.1`, `sharp-teal` preset).** `GA-01`–`GA-20` pre-production is done on the 8 GB host (see `HANDOFF-16GB.md`); hook selection (`HITL-2`) and everything from narration onward wait for the 16 GB host. Four legacy films remain preserved in place (Section 6).

---

## 1. Series Identity vs Siblings (`gym-101` & `gym-exercises`)

`series-gym-advanced` is visually, acoustically, and editorially distinct from both sibling series while staying inside the Sinew brand (`Tibi`, Cobalt Sculpt, evidence-graded science):

| Axis | `series-gym-101` (closing) | `series-gym-exercises` (sibling) | **`series-gym-advanced` (LOCKED)** |
|---|---|---|---|
| **Format & Length** | Landscape `1280×720`, `60–180 s` | Portrait `720×1280`, `30–50 s` | **Portrait `720×1280` (`9:16`), `30 s – 3 min` (`short` or `mid` per topic depth — never `long` for new films)** |
| **Background (Light)** | Dark obsidian (`#0C1019`) | Warm off-white lab paper (`#F6F3EC`) | **Cool Alabaster-Slate (`#F2F5F8`)** (`--ga-paper: #F2F5F8`, `--ga-plane: #E5EBF2`, `--ga-rule: #CDD6E2`) |
| **Primary / Secondary Ink** | `#F4F6FB` / `#A8B3CC` | `#1B1D29` / `#4A4E60` | **`#111827` (`16.21:1` AAA vs `#F2F5F8`)** / **`#3E4C5E` (`8.00:1` AAA)** |
| **Vibrant Series Accent** | Marigold `#FFB224` | Crimson-coral `#C2381F` | **Electric Teal `#00756D` (`5.10:1` AA on `#F2F5F8`)** — graphic-only fills/strokes may use brighter `#0D9488` (`3.42:1`) / `#14B8A6` (`2.27:1`), **never as text on light paper**. Warning/fatigue contrast bar ONLY: **Signal Orange `#C2410C` (`4.73:1` AA)**. |
| **Skin Effort Colors (Tibi ONLY)** | Coral / Marigold / Pale Cobalt | Coral / Marigold / Pale Cobalt | Coral prime `#F2553D` (`3.12:1`) · Marigold helper `#FFB224` (`1.65:1`, **skin only — never text!**) · Pale cobalt stabilizer `#8CAEFA` |
| **Text & Overlay Rule (`MGL-012`)** | Bare text, ghosted numerals | Bare text, ultra-minimal | **Sharp bare text — ZERO boxes, ZERO outlines, ZERO fills, ZERO borders, ZERO pills, ZERO drop shadows, ZERO formal slide notations** (`"PART 1/5"`, `"KEY TAKEAWAY"`, `"MYTH #1"`, `"01 / 08"`). |
| **Typography & Captions** | `Inter 700`, `#FFB224` (`bare-text`) | `Inter 300`, `#C2381F` (`sharp-thin`) | Display: **`Outfit 500–600`** (`-0.025em` tracking). Body/Labels: **`Inter 400–500`**. Mono/Data/Sources: **`JetBrains Mono 500`**. Captions (**`sharp-teal`**): `Inter 400` sentence case, `6.2u` (`44.6 px` on `720×1280`), `#3E4C5E` base, **`#00756D` Electric Teal spoken-word highlight**, zero box/outline/fill/shadow. |
| **Environment / Gym Design** | Dark obsidian corridor | Bare floor hairline grid | **Architectural Minimal Light Gym Studio:** cool alabaster-slate floor & subtle low-contrast studio wall panels (`#E5EBF2` / `#CDD6E2`), **a few restrained, realistic background gym props** (matte steel squat rack, dumbbell rack, flat/adjustable bench, cable column, stacked bumper plates) behind the action so depth reads immediately without cluttering Tibi. |
| **Camera & Animation Language** | Corridor glides | 1 opening move + calm profile | **Faster, longer, multi-stage camera choreography** + **sharp unboxed analytical motion graphics** (dual-curve racing charts, RIR/velocity gauges, ATP/PCr battery bars, Banister curves, SFR balance scales, torque/lever moment-arm arrows, split-screen rigs, ghosted silhouette trails). |
| **BGM** | `menu-playful` (`48 s`) | `upbeat-loop` (`57.64 s`) | **`pinecone-ambient`** (`assets/audio/bgm/electronic/pinecone-ambient.wav`, `evanjones4`, **CC0 1.0**, `109.97 s`, `48 kHz` stereo, crossfaded seamlessly via `qsin` for `120–180 s` films!). |
| **Voice** | `voxcpm2` `demo0001` | `voxcpm2` `demo0001` `podcast` | **VoiceStudio `mlx-audio/voxcpm2`, `profile_id="demo0001"`, `effect_preset="podcast"`, `voice_preset="fitness"`, `allow_fallback: false`** (16 GB host only!). Speed `1.04–1.10` with deliberate `slow` (`0.93–0.96`) beats on dense graphs/mechanisms (`MGL-003`). |
| **Language** | Plain `"you"` (`MGL-013`) | Plain `"you"` (`MGL-013`) | **Accessible intermediate-friendly coaching (`"you"` / `"your"`):** real sports science explained simply on first listen — plain everyday phrase first before introducing any needed training concept (`"reps left in the tank"` -> `RIR`, `"growth-per-cost"` -> `SFR`, `"fast muscle battery"` -> `PCr`). Zero gratuitous clinical muscle names. |

---

## 2. Locked Common Elements (Every New Film in `series-gym-advanced`)

### A. Format, Duration & Safe Zones
- **Resolution & FPS:** Portrait **`720×1280`** (`9:16`) at **`30 fps`** (`specs/format-presets.json`). Scales cleanly via `--u`, `--safe-*`, and `Studio.pick` for `1080×1920`.
- **Allowed forms (`specs/video-types.json`):**
  - **`short`** (`20–60 s`, target `45–58 s`): 1 mechanism, `<= 3` new terms (e.g., `GA-09`).
  - **`mid`** (`60–180 s`, target `135–175 s`): 1 mechanism + 1 worked case OR 2 linked mechanisms, `<= 6` new terms, mandatory re-hook every `35–45 s` (e.g., `GA-01`–`GA-08`, `GA-10`).
  - **No new `long` films** inside `series-gym-advanced` unless the owner explicitly lifts the 3-minute portrait ceiling.
- **Safe areas (portrait):** top `10%`, right `10%`, bottom `23.4%`, left `6%`; keep text/UI out of the right `12%` button rail below `52%` height.
- **Frame 0 live rule:** The hero lift or data tension is ALREADY visible and moving on frame 0 — zero blank fade-in, greeting, intro slate, or logo bumper.

### B. Palette & WCAG Contrast Lock (`sinew-lab.css` `#root[data-series="gym-advanced"]`)
- Canvas / paper `--ga-paper`: **`#F2F5F8`**
- Architectural plane / matte gym wall / bench pad base `--ga-plane`: **`#E5EBF2`**
- Hairline grid / wall seam / subtle steel edge `--ga-rule`: **`#CDD6E2`**
- Primary ink `--ga-ink`: **`#111827`** (`16.21:1` AAA vs `#F2F5F8`)
- Secondary / inactive caption ink `--ga-ink-2`: **`#3E4C5E`** (`8.00:1` AAA vs `#F2F5F8`)
- Primary text-safe accent `--ga-teal`: **`#00756D`** (`5.10:1` AA vs `#F2F5F8`)
- Graphic-only brighter teal `--ga-teal-graphic`: **`#0D9488`** (`3.42:1` — lines, bars, strokes, highlights ONLY; **never text**)
- Graphic-only peak teal `--ga-teal-bright`: **`#14B8A6`** (`2.27:1` — active glows/arcs/SVG fills ONLY; **never text**)
- Warning / fatigue contrast bar `--ga-signal`: **`#C2410C`** (`4.73:1` AA — fatigue, decay, error, warning curves/text)
- Tibi cobalt body: `#2A4FD8` (3D, `5.98:1` vs `#F2F5F8`) / `#2F56E0` (2D)
- Effort colors on Tibi's skin ONLY: Coral prime `#F2553D` (`3.12:1`) · Marigold helper `#FFB224` (`1.65:1` — **never text!**) · Pale cobalt stabilizer `#8CAEFA`
- Note: default `:root` (`#F6F3EC`) and `#root[data-theme="dark"]` (`#0C1019`) remain **100% untouched** so `gym-exercises` and `gym-101` are unaffected.

### C. Typography, Zero-Box Rule (`MGL-012`) & `sharp-teal` Captions
- **Locally bundled font families (declared literally in page CSS per `MGT-001`):**
  - Display: **`Outfit`** `500–600`, tracking `-0.025em`
  - Body / Labels / Pins: **`Inter`** `400–500`
  - Data / Equations / Sources: **`JetBrains Mono`** `500` (label floor `--fs-floor` = `3.1u` = `22.3 px` on `720 px` wide; tiny footer/education line `14–16 px` only in quiet open space)
- **Strict zero-box rule (`MGL-012`):** Zero boxes, zero outlines, zero fills, zero borders, zero pills, zero drop shadows, zero formal slide notations (`"PART 1/5"`, `"KEY TAKEAWAY"`, `"MYTH #1"`, `"SET 03 / 10"`). Use scale, alignment, spacing, thin hairline rules (`1.5–2 px`), and subtle ghosted oversized background numerals/letters only where orienting viewers helps.
- **Captions (`caption_preset: "sharp-teal"` in `specs/caption-presets.json` + `src/studio/studio-base.css`):**
  - `Inter 400`, sentence case, `size_u`: `portrait 6.2` (`44.6 px`), `landscape 4.3`, `square 4.8`.
  - `plate: "none"`, `outline: false`, zero fill/border/text-shadow.
  - Inactive words `#3E4C5E` (`8.00:1` AAA); **currently spoken word (and numbers) `#00756D` Electric Teal (`5.10:1` AA)** via pure color switch (`enter: "fade"`, `pop: 0`). Using the text-safe series accent as the highlight is allowed by `MGL-012` (2026-12-22 wording): it contrasts with the slate base ink and shares no meaning with the Signal Orange warning colour.
  - Word-timed from `audio/words.json` (`studio.py captions <slug> --timing words`), `1–3` words (`short`) / `2–4` words (`mid`), max 2 lines.
  - Lanes: `mid` optional in hook (`0–3 s`), `lower` default in body (`y ≤ 76.6%`), `upper` whenever floor/props/lower charts occupy the bottom third (`caption_lane: "upper"` in `storyboard.json`). At most 2 lanes per film.

### D. Architectural Minimal Light Gym Studio Environment
- Clean cool alabaster-slate studio floor with subtle matte wall panels (`#E5EBF2` / `#CDD6E2`) and a razor-thin floor hairline grid so perspective and camera motion read instantly.
- **Restrained real-life background gym props** (low-contrast matte steel/slate silhouettes behind the active station, NEVER between camera and Tibi, NEVER competing with the Electric Teal data layer):
  - Minimal power / squat rack upright + J-cups
  - Compact dumbbell rack silhouette
  - Flat or adjustable matte bench
  - Slim cable column / pulley stack
  - Stacked bumper plates leaning cleanly near a wall panel
- **Hero figure:** Accurate 3D Tibi (`T3`, `exercises3d.js`, valid bone anchor **`'hips'`** — never `'pelvis'`!), grounded feet/bench contacts, unoccluded working muscles, paired fault/comparison silhouettes where relevant. Never mix 2D and 3D Tibi in the same frame.

### E. Audio, BGM (`pinecone-ambient`) & Voice
- **BGM track:** **`pinecone-ambient`** (`assets/audio/bgm/electronic/pinecone-ambient.wav`, `evanjones4`, **CC0 1.0**, `109.97 s`, `48 kHz` stereo, `pcm_s16le`). Cerebral, analytical electronic ambient bed distinct from `menu-playful` (`gym-101`) and `upbeat-loop` (`gym-exercises`). For `120–180 s` films, extend with a seamless `qsin` crossfade.
- **Loudness & mixing (`MGL-011`):** Post-mux BGM sits **`24–28 LU` below speech** using the shared defaults (`sinew_sound.py` `bed_under_voice_db=22.0`; `studio.py build` mux in `AGENTS.md` section 7), with `fade_out=1.8 s` landing with the final visual beat (`MGL-006`).
- **SFX:** Tactile micro-sounds only (`sfx_peak=0.16`, soft ticks/clicks/low thuds snapped to real word/beat timestamps; **zero transition whooshes**).
- **Voice (`voice-director`):** VoiceStudio `mlx-audio/voxcpm2`, `profile_id="demo0001"`, `effect_preset="podcast"`, `voice_preset="fitness"`, **`allow_fallback: false`** (hard 16 GB Mac requirement; never use retired `am_adam`!). Speed `1.04–1.10` normally, `0.93–0.96` (`slow`) on dense charts/mechanisms, deliberate micro-pauses (`MGL-003`), clean `tts_text` for abbreviations (`R-I-R`, `S-F-R`, `C-N-S`, `P-C-r`, `M-E-V`, `M-R-V`, `R-D-L`, `R-O-M`).

### F. Language & Scientific Integrity (`MGL-010`, `MGL-013`)
- Direct, warm, intermediate-friendly coaching (`"you"` / `"your"`). Introduce advanced mechanisms in **plain everyday words first**, then attach the gym acronym briefly if the topic requires it. Avoid gratuitous clinical muscle names (`gastrocnemius`, `rectus femoris`, `pectoralis major`, `brachioradialis`, etc.) unless anatomically indispensable, and explain any term used (`MGL-002`).
- Every empirical claim, sample size, `n`, PMID, DOI, and **preprint flag** (`"preprint, not yet peer-reviewed"`) must be verified verbatim against Europe PMC REST API (`resultType=core`) or publisher source inside `research.json`, `research.md`, and `research/dossier.json`. Zero fabricated numbers, activation percentages, or citations.
- Grade `strong` ONLY with a systematic review or meta-analysis. Every film suggesting action carries the tiny unboxed line: **`General education, not medical advice`**.
- Automated checks never record human approval (`qa/fitness-signoff.json` and `HITL-2`/`HITL-3` require a named human owner).

---

## 3. Variable Elements — Camera Choreography & Motion-Graphic Toolkit

### A. Faster, Longer Multi-Stage Camera Moves (No Static Holds `>= 2 s`)
Pick the opening move the topic's geometry or data calls for. Repeating a move across releases is fine when it serves the idea (`MGL-005`); treat an identical opening on consecutive releases as a lead to check, not a failure:

| Opening / Transition Move | Kinetic Purpose |
|---|---|
| **Low-angle push-in -> settle** | Emphasizes load magnitude, spinal leverage, or bar height |
| **Sweeping 3/4 orbit (multi-stage)** | Reveals muscle role shifts, depth, and comparison silhouettes |
| **Crane / elevation drop to floor** | Connects bar/foot mid-foot geometry to studio ground grid |
| **Lateral tracking dolly** | Races dual stations or timeline progressions cleanly |
| **Rapid whip-pan pivot (action -> data)** | Snaps smoothly from 3D gym rep to sharp unboxed chart |
| **Tight pull-back reveal** | Starts on one joint/bar/gauge, opens to full gym context |
| **Top-down dive tilt -> 3/4** | Shows bilateral symmetry, bar path, or floor stance geometry |
| **Continuous linear close orbit (end)** | Ending always uses linear easing (`ease: 'none'`), never `sine.inOut` freeze |

### B. Unboxed Analytical Motion-Graphic Devices (Pick by Concept Fit)
All rendered razor-sharp (`1.5–2.5 px` strokes, `#00756D` / `#0D9488` teal vs `#C2410C` signal orange vs `#3E4C5E` slate on `#F2F5F8`, **ZERO boxes/pills**):

| Device | Best Concept Fit | Execution |
|---|---|---|
| **Dual-curve racing chart** | Volume vs. fatigue, rest rep decay, intra-session drop-off | Thin animated SVG polylines racing left-to-right with bare end-labels |
| **RIR / velocity meter** | Proximity to failure, straps grip bottleneck | Vertical/horizontal hairline bars + involuntary slowdown tick |
| **ATP/PCr battery gauge** | 60 s vs. 3 min rest recharge | Unboxed segmented hairline fill recharging over wall-clock ticks |
| **Banister fitness–fatigue curves** | Masked strength, deloads, overreaching | Three layered strokes (`fitness`, `-fatigue`, `preparedness = F - f`) |
| **SFR balance scale** | Barbell vs. machine/supported swaps | Pivoting hairline beam tipping between target tension and systemic cost |
| **Sarcomere / tension curve** | Lengthened partials vs. full ROM | Clean geometric filament overlap synced beside resistance-curve dead zone |
| **Split-screen rig comparison** | Active deload vs. week off, raw vs. straps | Thin center hairline divider comparing two live Tibi tracks or curves |
| **Torque / lever moment-arm arrows** | Joint shear, squat/deadlift/row leverage | Crisp plumb line + perpendicular lever arrow anchored to `'hips'` / joint |
| **Hairline calendar / timeline** | 7-day deload, 2× vs. 1× weekly split | Open tick timeline with bare day/set numbers, zero cards |
| **Ghosted silhouette trail** | Velocity slowdown, ROM half-cut, posture drift | Translucent cobalt contour trail marking previous rep/path |
| **Kinetic split-mask title** | Opening 0–1 s title cue | Bare `Outfit 600` phrase wiping up from an invisible baseline mask |

---

## 4. Standard Beat Blueprints (`short` & `mid`)

### A. `short` Form (`30–60 s`, e.g., `GA-09`, `reel-loop` arc, 6 scenes)
| Window | Beat | Job |
|---|---|---|
| `0–3 s` | **Hook** | Frame 0 live 3D tension + opening camera move + opening MG + question (`MGL-001`) |
| `3–12 s` | **Bottleneck / Stake** | Contrast the failure point visually (e.g., dual RIR meters) |
| `12–28 s` | **Mechanism** | Plain-words anatomy/physics proof synced to live Tibi movement |
| `28–42 s` | **Practical Fix** | Exact swap/cue demonstrated on the bar or station |
| `42–52 s` | **Caveat + Payoff** | Honest exception (e.g., raw competition specificity) + loop echo |
| `52–58 s` | **Close** | Linear pulling orbit + tiny unboxed education line + BGM lands (`MGL-006`) |

### B. `mid` Form (`60–180 s`, `GA-01`–`GA-08`, `GA-10`, `explainer-demonstration` arc, `8–12` scenes, `<= 16 s`/scene)
| Window (approx.) | Beat | Job |
|---|---|---|
| `0–5 s` | **Hook** | Frame 0 live rep/tension + unique opening camera + unique opening MG + clear question (`MGL-001`) |
| `5–25 s` | **Context / Intuitive Trap** | Name the common gym belief and why it feels true on the floor |
| `25–42 s` | **Mechanism Pt 1** | Plain-first explanation of core driver + `slow` beat on first graphic |
| `~35–45 s` | **Re-hook #1** | Surprise turn, data reveal, or visual contrast resetting attention |
| `45–85 s` | **Deep Evidence / Mechanism Pt 2** | Verified studies/meta-analyses framed honestly (preprints flagged!), dual-curve/gauge proof |
| `~80–90 s` | **Re-hook #2** | Practical twist ("Wait — so does that mean...?") |
| `90–130 s` | **Worked Demonstration** | Concrete comparison on Tibi (two lifts, two rest clocks, two splits) with real constraints |
| `~120–130 s` | **Re-hook #3** *(if `>= 145 s`)* | Hidden caveat / who breaks the rule |
| `130–160 s` | **Decision Rule & Nuance** | Clean actionable takeaway + honest limitation + `"General education, not medical advice"` |
| `Last 8–12 s` | **Close** | Continuous linear pullback orbit (zero freeze `>= 2 s`), Sinew mark, BGM lands (`MGL-006`) |

---

## 5. Production Lifecycle, `HITL` Gates & `8 GB` vs `16 GB` Split

Checkpoint numbers follow `.claude/skills/studio-orchestrator/SKILL.md`.

1. **Series style & backlog scope (done):** `SERIES-INSTRUCTIONS.md` + `sharp-teal` + `#F2F5F8` / `#00756D` + `30 s – 3 min` ceiling.
2. **Phase 1 (8 GB safe):** Europe PMC REST API (`resultType=core`, verbatim abstracts) -> `research.json` + `research.md` + `research/dossier.json` (`validate-research.py`, `fitness.py dossier`). `HITL-1` (scope) is skipped because the form is fixed per film.
3. **Phase 2 (8 GB safe):** `project.json`, `brief.json`, `fitness.json`, `beatmap.json`, `storyboard.json`, draft `src/narration.json`, `qa/story-review.json` (`"verdict": "in-progress"` until the owner confirms).
4. **`HITL-2` (hook) and `HITL-3` (blueprint summary, `MGL-009`):** owner picks 1 of 3 hooks per film and approves the scope/beat summary before TTS.
5. **Phase 3 prep (8 GB safe):** `node scripts/rig3d-check.js`, `studio.py sync`, provisional `src/cues.js`, `src/index.html`, `audio/generate_bed_and_sfx.py`, full `studio.py validate` / `script` / `direction` sweep.
6. **Phase 3 audio & alignment (16 GB ONLY):** VoiceStudio `voxcpm2` (`demo0001`, `podcast`, `--no-fallback`) -> Whisper `small.en` `audio/words.json` -> `studio.py captions <slug> --timing words` (`sharp-teal`) -> trim/crossfade `pinecone-ambient` & snap SFX -> `src/cues.js` re-timing.
7. **`HITL-4` (pre-render gate, 16 GB):** `frame-review.py --fonts google` contact-sheet eye inspection (`MGL-007`), `motion-qa.py composition`.
8. **Phase 4 render & QA (16 GB ONLY):** `studio.py build <slug>` -> `fitness-qa.py` + `fitness-gates.py` + `media-critic` -> **`HITL-5`**: human audio listen (`final_mix_listened`) + human accuracy sign-off (`qa/fitness-signoff.json`, `G1`/`G3`).

---

## 6. Legacy Films Migration / Grandfather Table (Preserved — NOT Deleted)

Four pre-existing projects live inside `projects/fitness/series-gym-advanced/` and are kept intact until the owner decides on restyling or archiving:

| Folder | Current Form & Dur | Current Style / Audio | Fits New `30 s – 3 min` Portrait Rule? | Recommended Disposition |
|---|---|---|---|---|
| `hip-thrust-vs-squat` | `short` · `45.8 s` portrait | Warm `#F6F3EC`, `am_michael`, synth `bed.wav`, `body-lab` v1 | **Yes** (`short`, `45.8 s`) | Eligible for future restyle to `#F2F5F8` / `#00756D` / `sharp-teal` / `pinecone-ambient` / `voxcpm2` |
| `knees-past-toes` | `short` · `52.6 s` portrait | Warm `#F6F3EC`, `am_michael`, synth `bed.wav`, `body-lab` v1 | **Yes** (`short`, `52.6 s`) | Eligible for future restyle to `#F2F5F8` / `#00756D` / `sharp-teal` / `pinecone-ambient` / `voxcpm2` |
| `standing-vs-seated-calf` | `short` · `50.2 s` portrait | Warm `#F6F3EC`, `am_michael`, synth `bed.wav`, `body-lab` v1 | **Yes** (`short`, `50.2 s`) | Eligible for future restyle to `#F2F5F8` / `#00756D` / `sharp-teal` / `pinecone-ambient` / `voxcpm2` |
| `upper-body-workout` | `long` · `316.2 s` portrait | Warm `#F6F3EC`, `am_michael`, no BGM/SFX, `body-lab` v1 | **No** (`316.2 s` exceeds `180 s` ceiling!) | **Grandfathered legacy special** — leave archived/untouched unless owner chooses to split into `mid` parts or move to standalone/long-form |

---

## 7. Open Pre-Production Checks

1. **Human listen + Earshot audit on `pinecone-ambient.wav`** (`assets/audio/bgm/electronic/pinecone-ambient.wav`, `109.97 s`, CC0 1.0): confirm zero vocals/speech tags, non-fatiguing timbre, and clean `qsin` crossfade loop seam for `120–180 s` films on the 16 GB host before publishing Video #1.
2. **Owner visual sign-off on light gym studio prop density:** confirm cool alabaster-slate `#F2F5F8` / `#E5EBF2` / `#CDD6E2` wall panels + restrained matte rack/bench/cable silhouettes balance depth without crowding Tibi on `720×1280` phones.
3. **`Studio.version` `1.20.1` + `sharp-teal` preset:** verified via `tests/test-short-form.py` and `workspace-governance.py`; propagated to every project with `studio.py upgrade --all` (2026-12-22).
4. **Owner selection on 4 legacy films (Section 6):** keep grandfathered vs restyle the 3 `short` films vs split/re-home `upper-body-workout`.
5. **Re-check `GA-01`–`GA-20` preprints & `HITL-2` hook selections** in `HANDOFF-16GB.md` before running `voxcpm2` synthesis.
