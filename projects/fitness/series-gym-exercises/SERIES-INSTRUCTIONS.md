# Gym Exercises — Series Production Instructions

> Series path: `projects/fitness/series-gym-exercises/`  
> Module: `fitness` · Brand: **Sinew** (mascot **Tibi**) · Style system: **`sinew-lab` (light)**  
> Scope: Crisp, single-exercise portrait explainers (**30–50 seconds** each) covering every major gym exercise.  
> Status: **Series initialized — no videos started yet.** Review `video-list.txt` and open pre-production items (Section 7) before scaffolding Video #1.

---

## 1. Series Identity vs Gym 101

`series-gym-exercises` is intentionally a distinct visual and pacing sibling to `series-gym-101`:

| Axis | `series-gym-101` (closing) | `series-gym-exercises` (this series) |
|---|---|---|
| Format & length | Landscape `1280×720`, `60–180 s` | **Portrait `720×1280` (`9:16`), `30–50 s`** |
| Background | Dark obsidian (`#0C1019`) | **Off-white warm lab paper (`#F6F3EC`)** |
| Subject scope | Whole muscle-group guides & rankings | **One major gym exercise per clip** |
| Typography & caption | Bare text, `Inter 700`, `#FFB224` highlight | **Sharp, thin, bare text**, `#C2381F` highlight (AA on light) |
| BGM | `menu-playful` *(prev. `guitar-synth-beat`)* | **`upbeat-loop`** (CC0 1.0, `57.64 s`, `126 BPM`) |

---

## 2. Common & Locked Elements (Identical Across EVERY Video)

Every video in this series MUST share these standards:

### A. Format & Technical Spec
- **Video type:** `short` (`specs/video-types.json`)
- **Duration:** **30–50 seconds** (`40–45 s` target sweet spot; never exceed `50 s` without splitting or re-scoping)
- **Aspect ratio & resolution:** **Portrait `9:16`**, default **`720×1280`** (scales cleanly via `--u` and `--safe-*` for `1080×1920`)
- **Frame rate:** **`30 fps`** (`specs/format-presets.json`)
- **Safe areas (portrait, `specs/format-presets.json`):** top `10%`, right `10%`, bottom `23.4%`, left `6%`; keep text/UI out of the right `12%` button rail below `52%` height.
- **Frame 0 rule:** The hero exercise is already visible and in motion on frame 0 — **no** blank fade-in, greeting, intro slate, or logo bumper.

### B. Background, Surfaces & Sharp Visual Language
- **Canvas background:** **Off-white `#F6F3EC`** (`sinew-lab` light theme — leave `data-theme` unset / light; do **not** use `data-theme="dark"`).
- **Floor & environment:** Clean, crisp minimalist geometric floor grid / subtle horizon cue on `#F6F3EC` (low-contrast architectural hairline grid, `#ECE5D8` / `#D6CFBF` range). No clutter, no heavy gym props behind the lift, no atmospheric haze or muddy vignettes.
- **Sharp objects & sharp text:** Every prop, line, vector path, hairline rule, and glyph must render **razor-sharp**:
  - Crisp geometry and high-contrast edges (no soft blurred glows, no neon halos, no drop-shadow fuzz, no rounded pill aesthetics).
  - Clean straight/crisp joints and minimal hard-edged styling for motion graphics (line caps/joins crisp, thin 1.5–2.5 px strokes at 720 px).
  - **One continuous 3D Tibi body (`T3`)** for lifts needing free camera, loaded resistance, and joint-angle proof (per `fitness-animation` and `fitness-anatomy`). Never mix 2D and 3D Tibi inside the same frame.
- **Color palette (`src/studio/styles/sinew-lab.css` light tokens — one meaning per color):**
  - Canvas / paper: `#F6F3EC` (`--c-paper`) · secondary plane `#ECE5D8` (`--c-paper-2`) · hairline rule `#D6CFBF`
  - Primary sharp ink: `#1B1D29` (`15.11:1` vs `#F6F3EC`) · secondary / inactive ink: `#4A4E60` (`7.43:1`)
  - Tibi body / accent: Cobalt `#2F56E0` (2D) / `#2A4FD8` (3D) (`5.37:1` vs `#F6F3EC`)
  - Effort colors *on Tibi's skin only*: Coral prime mover `#F2553D` · Marigold helper `#FFB224` · Pale cobalt stabiliser `#8CAEFA`
  - **Never use `#FFB224` marigold as text on `#F6F3EC`** — contrast is only `1.63:1` (fails AA).
  - Emerald `#17A673` / `#12A36E` only for graphic cues/indicators (for text on `#F6F3EC`, darken to `#0F766E` at `4.94:1` AA).

### C. Text & Overlay Rules (`MGL-012` — Strict Global Standard)
- **Zero boxes, zero outlines, zero fills, zero borders, zero pills** on ALL text (titles, labels, muscle callouts, pins, cues, disclaimers, captions). Pure floating text directly on the clean off-white canvas.
- **Zero formal slide notations:** Never write `"EXERCISE 01 / 36"`, `"STEP 2"`, `"COMMON MISTAKE #1"`, `"PART 1"`, chip tags, or boilerplate header bars.
- **Minimal on-screen text:** Short 1–4 word labels only — let the moving 3D body and sharp geometry carry the explanation.
- **Fonts (`sinew-lab`):**
  - Display / exercise name: `Outfit` (sharp sans, crisp tracking `-0.02em`, weight `300–500` or clean editorial contrast with `600` only if needed for a single anchor word — stay lean and sharp, never chunky slab blocks).
  - Body / pins / labels: `Inter` (regular/medium, clean sentence case).
  - Numbers / tempo / source lines (rare): `JetBrains Mono` (minimum `22 px` on `720 px` wide for labels, `14 px` for tiny disclaimer/source line).
- **Subtle anchor/numeral:** Optional ultra-subtle ghosted typographic motif behind Tibi only if it reinforces the frame cleanly (never cluttered, never boxed).

### D. Caption Style — Sharp, Thin, Spoken-Word Highlight
- **No box, no plate, no outline, no fill, no text-shadow** — pure bare typography placed over clean `#F6F3EC` backdrop space.
- **Sharp & thin feel:** Thin/light crisp sans weight — **`Inter` weight `300` or `400`** (clean upright letterforms, crisp tracking `-0.01em`, sentence case, **no** all-caps `bold-pop`). Size around **`6.2u–6.4u` (`45–46 px` on `720×1280`)** so thin strokes stay razor-legible on phones without breaking up.
- **Spoken-word highlight:**
  - Inactive caption words: `#4A4E60` (`7.43:1` vs `#F6F3EC`, sharp muted charcoal) or `#1B1D29` (`15.11:1`).
  - **Currently spoken word (and numbers):** **`#C2381F`** (existing `sinew-lab` `--c-negative` token — warm crimson-coral **complementary to cobalt `#2F56E0`**, **`4.88:1` WCAG AA** on `#F6F3EC`!). Alternate if a softer rust is preferred: `#C2410C` (`4.67:1` AA).
  - Pure crisp color switch (at or up to ~15 ms before word onset, never after) — no bounce/pop/glow/underline boxes.
- **Grouping & timing:** Word-timed from `audio/words.json` (`studio.py captions <slug> --timing words`), short-form **phrase cues (1–3 words, ≤ 18 chars per cue)**, max 2 lines.
- **Lanes:** Default `mid` in hook (`0–3 s`), `lower` in body (`y ≤ 76.6%` bottom edge, inside safe area). Switch to `upper` or `subject` (`caption_anchor`) whenever shoes, benches, bars, or floor-level joints occupy the lower third. At most two lanes per film.
- **Implementation note:** See Section 7 — add a dedicated shared preset (e.g., `sharp-thin`) to `specs/caption-presets.json` + `src/studio/studio-base.css` (and bump `Studio.version`) before producing Video #1 rather than writing per-video CSS overrides.

### E. Series Background Music (BGM) — Distinct From Gym 101
- **Locked track:** **`upbeat-loop`**
  - File: `assets/audio/bgm/playful/upbeat-loop.wav`
  - Creator / licence: `mistermender` · **CC0 1.0** (no attribution required)
  - Specs: `48 kHz`, stereo, `pcm_s16le`, **`57.64 s`** (covers **every** 30–50 s clip natively with **zero looping seams**!)
  - Measured via Earshot (`2026-12-20`): `126.0 BPM` · `LRA 3 LU` (even dynamic bed) · brightness `1.3 kHz` (leaves `3–6 kHz` vocal presence open) · bandwidth `20.5 kHz` · `p_real 0.95` (`real or pro-produced`, 0/15 windows lean synthesized) · match `z +2.86` (plausible, `#5/322`, `p_vs_alts >99%` vs singing vocals `<1%`, ambient `<1%`, heavy rock `<1%`) · AudioSet `Music 0.71, Change ringing 0.21, Musical instrument 0.16` (zero Speech/Vocal/Singing tags).
  - *Distinct from `series-gym-101`*, which used `menu-playful` (Sunsai, CC BY 4.0) and earlier `guitar-synth-beat`.
  - *Verification caveat:* Automated Whisper lyric transcription was not installed on this host; confirm by human listen before releasing Video #1.
  - *Fallback alternate (if owner prefers a colder/minimal electronic feel after listening):* `electro-pop-01` (`assets/audio/bgm/electronic/electro-pop-01.wav`, CC0 1.0, `22.54 s`, `112.3 BPM`, `LRA 0 LU`, requires seamless crossfade loop; Earshot `p_real 0.75`).
- **Mixing & loudness (`MGL-011`, 2026-12-21 ruling):**
  - **Post-mux BGM sits `24–28 LU` below speech** (`~ -40 to -44 LUFS` in a `-16 LUFS` master; `bed_under_voice_db=22.0` pre-mux with `volume=0.6` in mux).
  - Always trim from `0 s` (or a clean bar onset) to exact measured video length with smooth `0.5–0.8 s` fade-in and `1.5–2.0 s` fade-out landing with the final visual beat (`MGL-006`).
  - Mux at **`48 kHz` stereo** with `amix=inputs=N:duration=longest:dropout_transition=2:normalize=0`, pure constant linear gain, and `alimiter=limit=-1.6dB:level=disabled` (prevents `24 kHz` mono collapse, `+6 dB` auto-makeup, and outro loudness pumping).
- **Micro-SFX:** Subtle tactile accents only — soft tick at rep start, low soft thud at end-range/lockout, optional subtle spark chime at closing brand beat. **No whooshes** on educational dissolves.

### F. Voice, Language & Scientific Integrity
- **Voice delivery (`voice-director`):** Conversational, crisp, encouraging coaching tone (`fitness` preset — **never** retired `am_adam`). Lock the exact voice/speed before Video #1 (e.g., `am_michael` at `1.05` per `specs/voice-presets.json` or `am_liam` at `1.08–1.10` to match Gym 101 energy). Word budget: **~95–130 words** for `30–50 s`, deliberate micro-pauses on cues and mistakes (`MGL-003`), clean `tts_text` for hyphens/abbreviations (`"R-D-L"`, `"E-Z bar"`, `"three-one-one"`).
- **Plain, personal language (`MGL-013`):** Talk directly to the viewer (`"you"` / `"your"`). Zero clinical muscle jargon or journal speak — say `"chest"`, `"upper back"`, `"front of your thigh"`, `"lower back"`, `"muscle growth"`, not `pectoralis major`, `rectus femoris`, `hypertrophy`, `electromyography`, or `lumbar`. Keep on-screen labels equally plain.
- **Evidence & anatomy rules:**
  - Every lit-up muscle matches its role in `assets/fitness/data/exercises.json` (`fitness.py check`).
  - Never invent activation percentages, never claim an exercise `"isolates"` one muscle, never give medical/rehab advice. Include a tiny, unboxed `"General education, not medical advice"` line in clear empty space where action cues appear.
  - Use valid rig bone/skin anchors only (`hips`, never `pelvis`). Keep target muscles unoccluded by wardrobe/angles.

---

## 3. Variable Elements (MUST Be Present in Each Video, Varied Across Videos)

Every video MUST include **both** an opening camera movement and (when fitting the lift's object/mechanism) an opening motion-graphic object animation — **varied deliberately from clip to clip** so the series feels cohesive yet never mechanical.

### A. Opening Camera Movement (`0–3 s`, REQUIRED in every video — vary across clips)
Choose the camera move that best answers the lift's geometry (`Studio.space.shot` / 3D camera):

| Camera Move | Best Exercise Fit | What It Reveals Immediately |
|---|---|---|
| **Low-angle push-in** | Overhead press, pull-up, dip, standing calf raise | Vertical reach, height, lockout line |
| **Crane / elevation drop to floor** | Conventional deadlift, RDL, barbell squat, hip thrust | Bar over mid-foot, hip hinge setup |
| **Fast 3/4 orbit settle** | Bench press, incline press, cable row, lateral raise | Body angle, elbow path, working muscle depth |
| **Dolly pull-back (tight → full)** | Biceps curls, triceps pushdown, leg curl/extension | Starts on the target muscle or grip, reveals full posture |
| **Lateral track along load path** | Walking lunge, lat pulldown, skull crusher, cable fly | Full path of travel across the frame |
| **Top-down dive tilt → 3/4** | Bench press, push-up, rear delt fly, dumbbell fly | Elbow flare, grip width, symmetry |
| **Subtle whip-pan snap → settle** | High-energy hooks, split squat, dead bug, plank | Instant kinetic entry into the key mistake vs fix |

*Rule:* One deliberate opening move settling cleanly by `~2.5–3.0 s` — never stack conflicting orbits and cuts on the same cue. Vary adjacent releases so two consecutive clips don't open identically.

### B. Opening Motion-Graphic Technique for Object Animation (REQUIRED where appropriate — vary across clips)
Crisp, thin, **unboxed** vector/geometric animations anchored to the real 3D equipment or body:

| Motion-Graphic Technique | Appropriate When | Visual Execution (Off-White & Sharp) |
|---|---|---|
| **Bar / load-path stroke draw** | Barbell lifts, push-ups, pulldown, cables | Hairline dashed/solid path tracing vertically or in a J-curve in sync with rep 1 |
| **Joint-angle arc sweep** | Squat, RDL, bench, lunge, curl, lateral raise | Crisp geometric arc + illustrative degree tick at knee, hip, elbow, or shoulder |
| **Line-of-pull / gravity plumb line** | Deadlift, cable fly, triceps pushdown, face pull | Thin directional arrow showing resistance vector vs working joint |
| **Kinetic split-mask title reveal** | Any exercise opening | Sharp unboxed exercise name wiping up from an invisible baseline mask on frame 0–0.8 s |
| **Equipment assembly / axis snap** | Dumbbells, plates, bench incline angle, cable pulley | Clean geometric slide/snap highlighting bench angle (e.g. `30°`) or bar alignment |
| **Hairline tempo bar / rep tick** | Controlled eccentric lifts (RDL, calf raise, plank) | Minimal thin horizontal progress line (no pill, no box!) marking lowering/pause/lift |
| **Ghosted start-to-end silhouette trail** | Dynamic swings/arcs (lateral raise, curl, fly, lunge) | Faint crisp contour trail showing full range of motion |
| **Target muscle focus pulse** | Single-joint or isolation-style guides | Smooth cobalt → coral skin ramp timed to first rep initiation |

*Rule:* Every motion graphic must clarify a physical idea (path, angle, tension, range, tempo). Zero decorative particles, zero floating boxes, zero meaningless wobble.

### C. Other Allowed Per-Video Variations
- **Primary camera angle during explanation:** `front`, `side`, `back`, `three-quarter`, or `above` (match the cue — e.g., `back` for pull-up/row/calf, `side` for squat/deadlift/plank/bench depth, `front`/`3/4` for lateral raise/curls).
- **Hook angle & opening question (`MGL-001`):** One concrete, curiosity-led question unique to the exercise (e.g., *"Why does your lower back feel this more than your legs?"*). Always draft 3 hook options before starting a video.
- **Equipment prop:** Barbell, dumbbells, EZ-bar, cable stack, machine, bench, pull-up bar, dip bars, or bodyweight floor.
- **Mistake-vs-fix moment:** One single highest-impact error paired with an instant clean correction (morph or crisp side-by-side split without boxes).
- **Rep tempo:** Matched to the lift (e.g., `3-1-1` calf raise, controlled pause squat, steady cable pushdown).
- **Caption lane per scene:** `lower` default, switching cleanly to `upper` or `subject` when equipment sits low.

---

## 4. Standard Video Format / Beat Blueprint (`30–50 s`, Portrait `720×1280`)

Default target: **`42–45 s`** (trim tighter to `32–38 s` for simple bodyweight/isolation lifts; expand up to `50 s` only for multi-step compounds like deadlift/squat/bench).

| Window | Beat | What Happens On Screen | Narration Job |
|---|---|---|---|
| `0–3 s` | **Hook** | Frame 0 live rep + **opening camera move** + **opening motion-graphic object animation** + bare exercise name (mid-lane caption) | Concrete question or sharpest single insight (`MGL-001`). No greeting. |
| `3–12 s` | **Target & Setup** | Clean camera angle showing unoccluded working muscles lit on Tibi + 2–3 key setup alignments | Plain names for what it trains + exact start posture (`"your feet..."`, `"your grip..."`). |
| `12–28 s` | **How to Execute** | Clear rep mechanics in real time + slow highlight moment: bar/load path, joint angle, or tempo line | Step-by-step feel cue during lowering, pause, and driving back up. |
| `28–38 s` | **Mistake & Fix** | Show the #1 common error briefly (coral warning cue on wrong alignment or dashed trail), then snap/morph to the clean rep | One clear `"Don't do X — do Y instead"` contrast. |
| `38–45 s` *(max 50 s)* | **Takeaway & Close** | Clean wide/3/4 pullback with gentle live orbit (zero freeze ≥2 s!), subtle Sinew mark + general-education line, BGM lands naturally (`MGL-006`) | One memorable cue you can use on your very next set. |

---

## 5. Production Lifecycle & Quality Gates (Per Video)

When you start creating videos from `video-list.txt`, follow the standard 4-phase Motion Lab + Sinew workflow:

1. **Scaffold:** `python3 scripts/studio.py new <slug> --template <id> --type short --formats portrait --style sinew-lab --series gym-exercises --module fitness` (or `fitness.py new` then register in `series.json`). Keep all projects inside `projects/fitness/series-gym-exercises/<slug>/` (tracked in git per current .gitignore and MGT-013).
2. **Verify research & rig:** Confirm the exercise exists in `assets/fitness/data/exercises.json` and `src/studio/kits/fitness/exercises3d.js` (check `rig3d` support and anatomy highlights).
3. **Story & hook options:** Draft 3 hook directions (`MGL-001`) + short script (`~95–130` words, plain language per `MGL-013`) + planned opening camera move & opening motion graphic. Share summary for review before building (`MGL-009`).
4. **Audio & captions:** Synthesize via `voice-director` / `build-audio.py` (under `session-guard.py`), generate real `audio/words.json`, run `studio.py captions <slug> --timing words` using the series' sharp-thin preset, prepare `upbeat-loop` trimmed to exact duration at `24–28 LU` below speech (`MGL-011`).
5. **Visuals & pre-render gate:** Run `studio.py validate <slug>`, `fitness.py check`, `node scripts/rig3d-check.js <id>`, `frame-review.py` / `hyperframes snapshot` contact sheets. Inspect EVERY sheet by eye (`MGL-007`): verify crispness, off-white contrast, zero boxes/outlines, readable thin captions, zero occlusion/clipping, zero orphan shadows, and zero freezes ≥2 s.
6. **Render & review:** `studio.py build <slug>` (`--low-memory-mode` on 8 GB hosts, `< /dev/null`, sequential under `hostlock`), `fitness-qa.py`, `fitness-gates.py`, poster generation. Human review required for audio listening and accuracy sign-off (`MGL-010`).

---

## 6. File Map in This Series Folder

- `series.json` — Series metadata registered under `projects/fitness/module.json` (`slug: gym-exercises`, `kind: collection`, `style: sinew-lab`).
- `SERIES-INSTRUCTIONS.md` — This file (canonical style, common rules, variable rules, BGM, caption spec, format blueprint).
- `video-list.txt` — Simple master list of planned exercise video titles (edit freely before kicking off production).
- *(Later, once videos ship)* `series-learning.md` — Consolidated `/media-critic` learnings across completed clips.

---

## 7. Open Pre-Production Items (Complete Before Video #1)

1. **Add `sharp-thin` caption preset (shared runtime):** Current `bare-text` in `specs/caption-presets.json` and `src/studio/studio-base.css` uses `Inter 700` and `#FFB224` (optimized for dark obsidian Gym 101). Before rendering Video #1, add a shared light-canvas thin preset (e.g., `sharp-thin`: `Inter 300`/`400`, no plate/outline/fill/shadow, `#4A4E60`/`#1B1D29` base, `#C2381F` highlight), bump `Studio.version`, and run `studio.py upgrade --all` per `kit-release`.
2. **Confirm narration voice & speed:** Pick exact locked voice (`am_michael` `1.05` vs `am_liam` `1.08–1.10`) so all 30+ clips share one recognizable host voice.
3. **Human listen check on `upbeat-loop`:** Confirm the `57.64 s` CC0 track (`assets/audio/bgm/playful/upbeat-loop.wav`) feels right for sharp off-white gym clips and contains zero vocals/tags (since Whisper was unavailable on this host).
4. **Approve & sync `video-list.txt`:** Edit/trim/reorder `video-list.txt` as desired; once approved, add entries as `"status": "planned"` in `series.json` as batches enter production.
5. **Audit 3D exercise kit coverage:** Before scheduling a batch, check which titles already have `rig3d` support in `src/studio/kits/fitness/exercises3d.js` (e.g. squat, RDL, deadlift, hip thrust, split squat, forward lunge, leg press/curl/extension, lat pulldown, seated cable row, one-arm row, pull-up, overhead press, lateral raise, dumbbell press, curl, calf raise, seated calf raise, push-up, plank) and note upstream bugs (e.g., `barbell-bench-press` lockout reach noted in `series-gym-101/series-learning.md`) vs exercises needing new 3D rigs (e.g., incline DB press, dumbbell fly, chest dip, face pull, rear delt fly, incline/hammer curl, skull crusher, cable triceps pushdown, overhead triceps extension, goblet squat, hanging leg raise, dead bug).

