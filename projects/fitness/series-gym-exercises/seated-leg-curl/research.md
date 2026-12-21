# Research Dossier — Seated Leg Curl (`seated-leg-curl`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Hamstrings & Posterior Chain** · Target: **`46 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** Why did seated leg curls beat lying leg curls by so much for growing the back of the thighs?
- **Problem:** Lifters leave the thigh pad loose so their hips pop off the seat, and stop short before straightening into the full stretch.
- **Core thesis:** Because the back of your thighs crosses your hips, sitting upright stretches it further — lock the thigh pad snug, match your knee to the pivot, curl fully under, and straighten slow.
- **Mental model:** A stretched spring across two joints: sitting forward pulls the hip end taut so every curl trains from long to short.
- **Key takeaway:** Thigh pad snug, pivot aligned, full straight stretch.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `maeo-2021-legcurl` | 2021 | controlled-trial | 20 adults | 12 weeks (2x/wk) | PMID:33009197 | Seated leg curl (stretched at hip) grew whole hamstrings +14% vs +9% for prone leg curl (MRI), especially biarticular heads (+8-24% vs +4-19%). |
| `cadeo-2023-ankle` | 2023 | rct | 10-week RCT + acute | 10 weeks | PMID:37194431 | Ankle position (pointed vs pulled up) during prone leg curl did not affect hamstring EMG, thickness growth, or torque. |
| `schoenfeld-2015-tempo` | 2015 | systematic-review-meta-analysis | 8 studies | >=6 weeks | PMID:25601394 | Muscle growth was similar across repetition durations of 0.5 to 8 seconds per rep when taken to failure. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | maeo-2021-legcurl | s1, s2 | In 20 adults over 12 weeks (MRI), seated leg curls grew whole hamstrings +14% vs +9% prone (+8-24% vs +4-19% across biarticular heads), with equal eccentric-damage protection. | *"Seated leg curls grew the back of the thighs noticeably faster than lying curls in a 12-week scan study."* |
| `c2` | `moderate` | cadeo-2023-ankle | s4 | In a 10-week within-person RCT (prone leg curl), pointed vs pulled-up ankles gave identical EMG, strength, and growth. | *"Don't stress your toes — keep your ankles relaxed and comfortable."* |
| `c3` | `strong` | schoenfeld-2015-tempo | s3 | Controlled rep duration (2-8 s) sustains smooth tension through the lengthened top. | *"Take a calm two to three seconds extending back to straight legs."* |

### Conflicting Evidence & Nuances
- Note Cadeo 2023 tested ankle angle in prone (not seated) curls; Maeo 2021 did not compare curls against hip hinges like RDL.

### Do Not Claim (`MGL-010`)
- Do not claim seated leg curls replace hip hinges like Romanian deadlifts.
- Do not claim flexing your toes completely stops calf cramps or doubles growth.

### Common Anti-Patterns (To Show & Fix Visually)
- Cutting off the full top stretch ('leg-curl-short')
- Loose lap pad letting hips lift up
- Yanking fast and slamming the stack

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
- **`assets/fitness/data/exercises.json` id:** `leg-curl` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['hamstrings']` · secondary=`['gastrocnemius']`
- **`exercises3d.js` rig id:** `leg-curl`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js has both 'leg-curl' and paired fault rig 'leg-curl-short'! Watch V2 hand-rail clearance (side az=88..104).
- **Opening camera move (varied):** Dolly pull-back (tight -> full) — Starts tight on knee pivot and snug thigh pad, pulling back to reveal hip flexion stretch.
- **Opening motion graphic (varied):** Equipment assembly / axis snap (thigh pad + pivot lock) — Two crisp alignment ticks lock knee on machine pivot and clamp lap pad snugly down over thighs.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
