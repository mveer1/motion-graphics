# Research Dossier — Barbell Bent-Over Row (`barbell-bent-over-row`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Back** · Target: **`45 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How do torso angle and spine bracing balance symmetric back loading against lower-back demand in a barbell bent-over row?
- **Problem:** Lifters heave their chest upright with every rep using hip momentum, shifting the work off the back and tiring the lower back.
- **Core thesis:** Lock your hips back in a firm hinged stance and pull the bar smoothly toward your lower ribs without bobbing your torso.
- **Mental model:** A rigid steel crane arm: your hips and flat back lock the boom in place while only your arms winch the weight up.
- **Key takeaway:** Hinge solid, torso still, pull elbows past your ribs.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `fenwick-2009-row` | 2009 | acute-mechanistic | 7 men | Acute | PMID:19620925 | Standing bent-over row loaded the whole back symmetrically and created the highest spine stiffness, but also the largest lumbar spine load. |
| `fischer-2025-row` | 2025 | acute-mechanistic | 16 men | Acute | PMID:40513198 | Comparing full, upper-half, and lower-half ROM on prone barbell rows (2 s up / 2 s down): lat excitation was modestly higher in upper-half ROM (d=-0.58), while mid-trap peaked slightly higher in full/lower-half ROM. |
| `aasa-2022-spine` | 2022 | observational | 24 lifters (70% 1RM) | Acute | PMID:31718474 | Even elite lifters showed 1-8° lumbar alignment variation across deadlift reps (ICC 0.69-0.99) — consistent bracing matters more than rigid zero-movement perfection. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `preliminary` | fenwick-2009-row | s2, s5 | In 7 men comparing row variations, standing bent-over row produced high symmetric back activation and highest spine stiffness — along with the largest lumbar spine load. | *"Bent-over rows work your whole back — and ask your lower back to brace hard too."* |
| `c2` | `preliminary` | fischer-2025-row | s4 | In 16 trained men doing prone barbell rows, upper-half ROM modestly raised lat excitation while full/lower-half modestly favored mid-trap. | *"Pull all the way toward your ribs and lower cleanly with control."* |
| `c3` | `moderate` | aasa-2022-spine | s3 | Even competitive lifters keep consistent lumbar alignment across hinge reps (1-8° variation), favoring steady bracing over stiff perfection. | *"Set a solid, flat-back angle and keep it steady through the set."* |

### Conflicting Evidence & Nuances
- Fenwick 2009 tested only 7 men; lifters with sensitive lower backs can get comparable upper-back demand from chest-supported or seated rows.

### Do Not Claim (`MGL-010`)
- Do not tell people with acute lower-back pain to push heavy bent-over rows.
- Do not claim exact 45° is mandatory for every lifter.

### Common Anti-Patterns (To Show & Fix Visually)
- Bobbing torso upright into a shrug-row
- Rounding the lower back under heavy plates
- Bouncing the bar off the stomach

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
- **`assets/fitness/data/exercises.json` id:** `barbell-bent-over-row` (present: `NO — needs entry`)
- **Recorded muscles (`exercises.json`):** primary=`TBD` · secondary=`TBD`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`needs-new`**
- **Engineering note:** NEEDS NEW 3D RIG: adapt RDL hinge torso pose (~45° hip hinge) with vertical barbell row pull (missing from exercises.json & exercises3d.js).
- **Opening camera move (varied):** Crane / elevation drop to floor — Starts slightly high over the back and drops down into sharp side profile revealing the locked hip hinge.
- **Opening motion graphic (varied):** Joint-angle arc sweep (torso angle) — Crisp geometric arc holds Tibi's torso angle locked steady (~45°) across reps while bar rises.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
