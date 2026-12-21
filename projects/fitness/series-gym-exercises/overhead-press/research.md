# Research Dossier — Overhead Press (`overhead-press`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Shoulders** · Target: **`45 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How do ribcage stacking, elbow plane, and seated vs standing stability shape the overhead press?
- **Problem:** Lifters flare elbows flat out to the sides and arch their lower back dramatically to push heavy weights overhead.
- **Core thesis:** Angle your elbows slightly forward in front of your torso, keep your ribs stacked down over your hips, and press straight up over your ears.
- **Mental model:** A stacked column: wrists over elbows over shoulders, with ribs nailed gently down over your hips.
- **Key takeaway:** Elbows slightly forward, ribs down, press straight up.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `saeterbakken-2013-ohp` | 2013 | acute-mechanistic | 15 men | Acute | PMID:23096062 | Standing dumbbells elicited higher front, side, and rear shoulder EMG than seated barbell, while allowing ~7-10% lower 1RM load. |
| `dicus-2018-ohp` | 2018 | acute-mechanistic | 21 adults | Acute | PMID:29997723 | More stable dumbbell pressing (mass aligned over shoulder) produced higher front-deltoid EMG (63.3%) than kettlebell pressing (57.9%, p<0.05). |
| `blazkiewicz-2022-ohp` | 2022 | acute-mechanistic | 20 adults | Acute | PMID:36560129 | Seated overhead press showed no statistically significant muscle activity differences between dumbbells and kettlebells at matched loads. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | saeterbakken-2013-ohp | s2 | In 15 men at 80% 1RM, standing dumbbells raised shoulder EMG above seated barbell, while seated pressing allowed ~7-10% heavier 1RM loads. | *"Seated dumbbells give solid stability while working every side of the shoulder."* |
| `c2` | `preliminary` | dicus-2018-ohp | s3 | In 21 adults, dumbbells (mass aligned with shoulder) recruited more front shoulder than kettlebells (p<0.05). | *"Stacking the dumbbell directly above the wrist keeps shoulder leverage clean."* |
| `c3` | `preliminary` | blazkiewicz-2022-ohp | s4 | Preliminary comparison (n=20) found similar overall muscle activity across seated dumbbell and kettlebell presses at matched load. | *"Control every lower back down smoothly to ear or chin level."* |

### Conflicting Evidence & Nuances
- Seated vs standing trades raw load/stability for core demand — both work well depending on whether you want trunk bracing or shoulder focus.

### Do Not Claim (`MGL-010`)
- Do not claim seated pressing 'isolates' the front shoulder completely.
- Do not advise arching heavily into pain.

### Common Anti-Patterns (To Show & Fix Visually)
- Arching lower back off the bench ('overhead-press-arch')
- Flaring elbows straight out sideways like goalposts
- Pushing head far forward at the bottom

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
- **`assets/fitness/data/exercises.json` id:** `overhead-press` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['deltoid', 'triceps-brachii']` · secondary=`['trapezius', 'serratus-anterior', 'pectoralis-major']`
- **`exercises3d.js` rig id:** `overhead-press`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js has both 'overhead-press' (seated DB) and paired fault rig 'overhead-press-arch'!
- **Opening camera move (varied):** Low-angle push-in — Starts low looking up the vertical pressing column showing ribcage alignment and elbow path.
- **Opening motion graphic (varied):** Bar / load-path stroke draw (vertical stacked line) — Sharp crimson vertical plumb line aligns wrist directly over elbow directly over shoulder.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
