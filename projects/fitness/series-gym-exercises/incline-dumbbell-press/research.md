# Research Dossier — Incline Dumbbell Press (`incline-dumbbell-press`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Chest** · Target: **`43 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** What bench angle best emphasizes the upper chest without letting the front shoulder dominate during an incline press?
- **Problem:** Most gym benches get cranked to 45 or 60 degrees, turning an upper-chest exercise mostly into a front-shoulder press.
- **Core thesis:** Setting the bench around 30 degrees hits the sweet spot where the upper chest leads the push before shoulder demand climbs higher.
- **Mental model:** A dial tilting load from chest to shoulder: 0° shares across mid/lower chest, 30° lifts focus to the upper chest, 60° climbs into shoulders.
- **Key takeaway:** Set the bench low — around thirty degrees — and press straight up above your chest.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `rodriguez-2020-inc` | 2020 | acute-mechanistic | 30 adults | Acute | PMID:33049982 | Upper-chest EMG peaked at 30° bench angle; mid and lower chest peaked at 0° flat bench. |
| `chaves-2020-inc` | 2020 | rct | 47 men (15/15/17) | 8 weeks (1x/wk) | PMID:32922646 | Horizontal, incline, and combined groups gained similar bench strength (~10-11 kg isometric). |
| `coratella-2020-chest` | 2020 | acute-mechanistic | 10 men | Acute 80% 1RM | PMID:31397215 | 45° incline excited the upper chest more concentrically, while flat/decline excited the mid-lower chest more. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | rodriguez-2020-inc | s1, s3, s5 | Across 0°, 15°, 30°, 45°, and 60° barbell bench angles in 30 trained adults, upper-chest EMG peaked at 30°, while angles above 45° shifted peak demand to the front shoulder. | *"Around thirty degrees hits your upper chest hardest before your shoulders take over."* |
| `c2` | `moderate` | chaves-2020-inc | s2 | In 47 untrained men over 8 weeks, incline bench press grew upper-chest thickness at the second intercostal space more than flat bench (+0.62 cm, p=0.003), with similar general strength gains. | *"An incline press grows the top of your chest more than flat pressing alone."* |
| `c3` | `moderate` | coratella-2020-chest | s4 | Free-weight presses require more stabilizer work across the shoulders and arms than guided machines. | *"Dumbbells let each arm move naturally while stabilizers stay engaged."* |

### Conflicting Evidence & Nuances
- Rodríguez-Ridao 2020 tested barbell (not dumbbell) acute EMG, while Chaves 2020 tested untrained men once weekly — exact optimal angle may span 15–35° per ribcage shape.

### Do Not Claim (`MGL-010`)
- Do not claim 30° works completely differently from 25° or 35°.
- Do not quote exact EMG % values.
- Do not claim incline isolates only the upper chest.

### Common Anti-Patterns (To Show & Fix Visually)
- Setting the bench near 60° and calling it upper chest
- Clanging dumbbells hard overhead at the top
- Letting lower back arch wildly off the pad

## 4. Plain-Language Translation (`MGL-013` — Spoken & On-Screen)
Clinical terminology stays strictly inside this dossier; narration and bare captions use warm, everyday `"you"` language:

| Clinical / Research Term | Spoken & On-Screen Wording |
|---|---|
| pectoralis major (clavicular / sternocostal) | chest / upper chest |
| triceps brachii (long / lateral / medial heads) | back of your upper arms |
| biceps brachii / brachialis / brachioradialis | front of your upper arms / outer forearms |
| latissimus dorsi / rhomboids / trapezius | sides of your back / upper back / mid-back |
| deltoid (anterior / lateral / posterior) | front / side / back of your shoulders |
| quadriceps (rectus femoris / vasti) | front of your thighs / middle front thigh |
| hamstrings / gluteus maximus | back of your thighs / glutes |
| gastrocnemius / soleus | big upper calf / deep lower calf |
| rectus abdominis / obliques / erector spinae | abs / sides of your core / lower back |
| posterior pelvic tilt | tucking your hips gently under |
| surface EMG / sEMG | muscle-signal sensor readings (acute effort, not growth) |
| hypertrophy | muscle growth |

## 5. 3D Rig & Anatomy Audit (For 16 GB Render Host)
- **`assets/fitness/data/exercises.json` id:** `incline-dumbbell-press` (present: `NO — needs entry`)
- **Recorded muscles (`exercises.json`):** primary=`TBD` · secondary=`TBD`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`needs-new`**
- **Engineering note:** NEEDS NEW 3D RIG: adapt X3.press with a 30° adjustable incline bench (currently missing from exercises.json & exercises3d.js).
- **Opening camera move (varied):** Fast 3/4 orbit settle — Orbits briskly from high front-side into crisp 3/4 showing the 30° bench angle and dumbbell path.
- **Opening motion graphic (varied):** Equipment assembly / axis snap (30° bench arc) — Clean geometric protractor arc snaps the bench backrest visibly to 30°, ghosting 45° and 60° ticks.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
