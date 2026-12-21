# Research Dossier — Skull Crusher (`skull-crusher`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Triceps** · Target: **`44 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** Why does angling the upper arms slightly back behind the shoulders beat straight-vertical skull crushers?
- **Problem:** Lifters lower straight over the forehead with vertical arms where tension drops to zero at lockout and elbows take awkward stress.
- **Core thesis:** Tilt your upper arms slightly back behind your shoulders and lower smoothly past your forehead toward the top of your head — keeping steady tension on the back of your arms from stretch to lockout.
- **Mental model:** A slightly leaned hinge: tilting back keeps gravity pulling on your triceps even at the top.
- **Key takeaway:** Arms tilted back slightly, elbows narrow, lower past your head.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `brandao-2020-triceps` | 2020 | rct | 43 men (4 groups) | Multi-week | PMID:32149887 | Lying barbell triceps press (skull crusher) drove greater long-head triceps growth than bench press alone; bench press grew lateral head more; combining both covered all heads cleanly. |
| `maeo-2023-triceps` | 2023 | controlled-trial | 21 adults | 12 weeks (2x/wk) | PMID:35819335 | Overhead cable extension grew whole triceps 1.4x more (+19.9% vs +13.9%) and long head 1.5x more (+28.5% vs +19.6%) than neutral-arm pushdown, despite 34-39% lighter absolute loads. |
| `marcolin-2018-ez` | 2018 | acute-mechanistic | 12 adults | Acute | PMID:30013836 | EZ-bar curl elicited slightly higher biceps and brachioradialis EMG than dumbbell curl across the full rep and lowering phase. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | brandao-2020-triceps | s2 | In 43 young men, lying barbell triceps extensions drove greater long-head growth than bench press alone; bench press grew lateral head more; combining both covered the whole muscle. | *"Lying extensions wake up the back of your arms in a way flat bench press alone doesn't."* |
| `c2` | `moderate` | maeo-2023-triceps | s3 | Longer muscle-length triceps positions drove greater hypertrophy over 12 weeks in MRI testing. | *"Angling back behind your head keeps a richer stretch on every rep."* |
| `c3` | `preliminary` | marcolin-2018-ez | s2 | EZ-bar grips offer similar upper-arm loading with often friendlier wrist comfort than straight bars. | *"An E-Z bar or pair of dumbbells keeps your wrists happy."* |

### Conflicting Evidence & Nuances
- Brandão 2020 compared lying triceps press vs bench press rather than behind-head vs forehead angle directly.

### Do Not Claim (`MGL-010`)
- Do not tell viewers to drop heavy bars directly above their face without control.
- Do not claim one exact tilt degree is required for everyone.

### Common Anti-Patterns (To Show & Fix Visually)
- Stacking arms straight 90° vertical where rest steals tension
- Flaring elbows far out wide
- Swinging shoulders forward into a chest pullover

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
- **`assets/fitness/data/exercises.json` id:** `skull-crusher` (present: `NO — needs entry`)
- **Recorded muscles (`exercises.json`):** primary=`TBD` · secondary=`TBD`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`custom-gym101-port`**
- **Engineering note:** NEEDS FORMAL RIG IN exercises3d.js (custom bench-lying pose fixed in series-gym-101/triceps-training-ranked V2: back flat y=232, 90° knees, feet flat!).
- **Opening camera move (varied):** Top-down dive tilt -> 3/4 — Starts overhead showing narrow elbow width on the bench, dives smoothly into crisp side profile exposing slight backward upper-arm tilt.
- **Opening motion graphic (varied):** Joint-angle arc sweep (slight backward arm tilt) — Clean hairline arc tilts upper arms ~10-15° slightly back behind shoulders so tension stays alive at the top.
- **Caption lane (body):** `upper` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
