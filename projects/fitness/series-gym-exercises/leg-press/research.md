# Research Dossier — Leg Press (`leg-press`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Quads & Glutes** · Target: **`44 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How deep should you lower the leg press sled without lifting your hips, and how much does foot placement really change?
- **Problem:** Lifters drop the sled too far so their tailbone curls up off the pad, or lock their knees violently backward under heavy stacks.
- **Core thesis:** Lower smoothly as deep as your knees bend while your hips stay glued flat to the seat pad, then press back up stopping just short of a hard knee snap.
- **Mental model:** A pinned spine rail: your tailbone is superglued to the back pad — stop descending the instant it wants to peel up.
- **Key takeaway:** Hips glued down, deep smooth bend, no hard knee snap.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `martin-2020-lp-rev` | 2020 | systematic-review | PRISMA review | Acute | PMID:32605065 | Leg press recruits vastus lateralis and medialis highest, followed closely by rectus femoris, rising as knees bend deeper. |
| `dasilva-2008-lp` | 2008 | acute-mechanistic | 14 women | Acute | PMID:18545207 | Low foot placement increased quadriceps (rectus femoris, vastus lateralis) and calf EMG, while high foot placement increased gluteus maximus EMG. |
| `escamilla-2001-lp` | 2001 | acute-mechanistic | 10 men | Acute | PMID:11528346 | Free squat generated higher quad and hamstring EMG and greater knee compressive forces than both high- and low-foot leg press. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | martin-2020-lp-rev | s2, s3 | Systematic review confirms leg press produces greatest sEMG in the front thigh muscles (vasti then rectus femoris), rising with deeper knee flexion. | *"Leg press loads the front of your thighs hard — deeper bending increases that demand."* |
| `c2` | `preliminary` | dasilva-2008-lp, martin-2020-lp-rev | s2 | Low foot placement increased quad EMG while high foot placement favored glutes in 14 women, though the 2020 review notes overall variant evidence remains mixed. | *"A middle-to-slightly-low comfortable foot spot works smoothly for most lifters."* |
| `c3` | `moderate` | escamilla-2001-lp | s4 | Leg press lowers spinal loading vs free squats while demanding knee control; knee forces rise with deeper flexion (n=10). | *"Control the reversal smoothly without snapping knees hard straight."* |

### Conflicting Evidence & Nuances
- Da Silva 2008 (n=14) found foot-height EMG shifts, while Martín-Fuentes 2020 systematic review cautioned overall evidence across studies isn't compelling yet.

### Do Not Claim (`MGL-010`)
- Do not claim low-foot placement completely isolates quads or high-foot isolates glutes.
- Do not hyperextend locked knees under heavy plates.

### Common Anti-Patterns (To Show & Fix Visually)
- Curling lower back and lifting hips off the seat pad ('leg-press-deep')
- Bouncing rapidly off the bottom stops
- Violently slamming knees backward straight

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
- **`assets/fitness/data/exercises.json` id:** `leg-press` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['quadriceps', 'gluteus-maximus']` · secondary=`['adductors']`
- **`exercises3d.js` rig id:** `leg-press`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js has both 'leg-press' and paired fault rig 'leg-press-deep'! Note V2 camera tip: az=88..102.
- **Opening camera move (varied):** Top-down dive tilt -> 3/4 — Dives gently toward the sled platform into crisp dead-side view showing hips pinned into the pad.
- **Opening motion graphic (varied):** Hairline tempo bar / rep tick — Clean thin diagonal sled-path line tracks lowering depth and flags hip lift off the seat pad.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
