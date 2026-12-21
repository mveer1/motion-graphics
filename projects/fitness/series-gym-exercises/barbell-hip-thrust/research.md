# Research Dossier — Barbell Hip Thrust (`barbell-hip-thrust`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Hamstrings & Posterior Chain** · Target: **`46 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How do vertical shins and a tucked-rib lockout hit your glutes without overarching your lower back during barbell hip thrusts?
- **Problem:** Lifters crank their lower back at the top with chin flung to the ceiling, or set feet too close/far so quads or hamstrings steal the drive.
- **Core thesis:** Anchor shoulder blades cleanly on the bench edge, set feet so your shins stand straight vertical at the top, keep chin tucked gently forward, and finish by squeezing hips level — not arching your back.
- **Mental model:** A folding bridge locking flat: ribs and hips hinge together as one rigid plank stopping perfectly level at the top.
- **Key takeaway:** Vertical shins, chin forward, lock hips without arching.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `plotkin-2023-ht-sq` | 2023 | rct | 34 adults (18 HT / 16 SQ) | 9 weeks (15-17 sessions) | PMID:37877099 | Hip thrust and back squat produced similar glute MRI growth despite higher day-1 glute EMG in hip thrust. |
| `neto-2019-ht-rev` | 2019 | systematic-review | 12 studies | Acute & chronic | PMID:31191088 | Hip thrust elicited higher glute and biceps femoris EMG than squat; straight-bar deadlift showed higher biceps femoris EMG than hip thrust. |
| `contreras-2015-ht` | 2015 | acute-mechanistic | 13 women | Acute | PMID:26214739 | Barbell hip thrust elicited higher upper/lower glute and biceps femoris EMG than back squat at 10RM, with similar vastus lateralis EMG. |
| `delgado-2019-ht` | 2019 | acute-mechanistic | 8 men | Acute | PMID:31356511 | At 1RM, hip thrust beat squat in glute EMG (p=0.038) and matched RDL (p=0.285), while squat led vastus lateralis EMG. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | plotkin-2023-ht-sq | s2 | In 34 untrained adults over 9 weeks (MRI), barbell hip thrust and back squat produced similar glute hypertrophy despite higher day-1 glute EMG in hip thrust; back squat grew more quads and adductors. | *"Hip thrusts build glutes strongly without overloading the front of your thighs — great paired with squats."* |
| `c2` | `moderate` | neto-2019-ht-rev | s2 | Systematic review (12 studies) confirms hip thrust elicits higher glute EMG than back squats, with mixed evidence on chronic sprint speed transfer. | *"Drive smoothly through your whole foot to full hip extension."* |
| `c3` | `preliminary` | contreras-2015-ht, delgado-2019-ht | s3 | Trained lifters showed strong upper/lower glute EMG on hip thrusts at 10RM and 1RM loads (n=13, n=8). | *"Pause briefly at the flat top for a clean glute squeeze."* |

### Conflicting Evidence & Nuances
- Contreras 2015 & Neto 2019 emphasize higher glute EMG vs squat, whereas Plotkin 2023 MRI RCT showed similar glute growth over 9 weeks — acute EMG ≠ guaranteed extra growth! (Also note Plotkin 2026 correction notice exists for exact CI typography, PMID:43017308.)

### Do Not Claim (`MGL-010`)
- Do not claim hip thrusts destroy squats for glute growth.
- Do not quote exact Plotkin 2023 CI numbers without checking the 2026 correction.

### Common Anti-Patterns (To Show & Fix Visually)
- Overarching lower back at the top to gain height
- Throwing head backward looking at the ceiling
- Placing feet way too far forward (hamstrings cramp) or close (heels lift)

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
- **`assets/fitness/data/exercises.json` id:** `hip-thrust` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['gluteus-maximus']` · secondary=`['hamstrings', 'quadriceps', 'adductors']`
- **`exercises3d.js` rig id:** `hipthrust`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js X3.hipthrust!
- **Opening camera move (varied):** Fast 3/4 orbit settle — Orbits from front-low into crisp true side profile showing vertical shins and flat top lockout.
- **Opening motion graphic (varied):** Joint-angle arc sweep (vertical shin + tucked pelvis) — Twin hairline checks verify 90° vertical shins at top and ribs stacked level over hips.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
