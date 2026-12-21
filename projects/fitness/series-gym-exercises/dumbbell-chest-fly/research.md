# Research Dossier — Dumbbell Chest Fly (`dumbbell-chest-fly`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Chest** · Target: **`44 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How do dumbbell flyes differ from presses in tension profile and elbow angle, and why is controlled depth key?
- **Problem:** Lifters either turn flyes into heavy presses by bending elbows steeply, or drop straight-armed weights too deep and yank the front shoulder.
- **Core thesis:** Think of hugging a wide barrel with a soft, frozen elbow bend — slowing the bottom stretch where dumbbells pull hardest, and treating flyes as a smooth chest accessory.
- **Mental model:** A wide hinged door swing: the elbows lock into one soft angle so only your upper arms sweep open and hug closed.
- **Key takeaway:** Keep a soft bend locked in your elbows and open only to a comfortable stretch.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `welsch-2005-fly` | 2005 | acute-mechanistic | 12 adults | Acute 6RM | PMID:15903389 | Peak chest and front-shoulder activation did not differ across barbell press, dumbbell press, and dumbbell fly. |
| `korakakis-2023-tech` | 2023 | narrative-review | Synthesis | Multi-week | PMID:38249086 | Recommends a range of motion emphasizing longer muscle lengths and a controlled 2-8 s rep tempo for hypertrophy. |
| `schoenfeld-2017-load` | 2017 | systematic-review-meta-analysis | 21 studies | >=6 weeks | PMID:28834797 | High-load (>60% 1RM) produced greater maximal 1RM strength gains than low-load (<=60% 1RM). |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | welsch-2005-fly | s2, s4 | In 12 adults at 6RM, peak chest EMG matched presses, but dumbbell flyes had significantly shorter relative time of activation — making them best as an accessory movement. | *"Flyes shine as a light-to-moderate stretch move after your main press."* |
| `c2` | `moderate` | korakakis-2023-tech | s3 | Emphasizing controlled range of motion at longer muscle lengths supports muscle growth when loads stay smooth. | *"Pause briefly in a comfortable stretch where the chest works hardest."* |
| `c3` | `strong` | schoenfeld-2017-load | s5 | Lighter-to-moderate weights pushed close to effort can build muscle comparably to heavier loads. | *"Skip ego weight — clean control beats dropping heavy bells."* |

### Conflicting Evidence & Nuances
- Because gravity pulls straight down, resistance nearly vanishes at the very top of a flat dumbbell fly compared with cable flyes.

### Do Not Claim (`MGL-010`)
- Do not claim dumbbell flyes keep constant tension at the top.
- Do not prescribe exact elbow degrees as universal.

### Common Anti-Patterns (To Show & Fix Visually)
- Fully locking straight elbows under heavy load
- Bending elbows aggressively into a chest press
- Dropping elbows far below the bench with shoulder strain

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
- **`assets/fitness/data/exercises.json` id:** `dumbbell-fly` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['pectoralis-major']` · secondary=`['deltoid', 'biceps-brachii', 'serratus-anterior']`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`needs-new`**
- **Engineering note:** NEEDS NEW 3D RIG: add dumbbell-fly to exercises3d.js (top/3/4 wide-arc flat-bench solver; check chest-training-guide for reference patterns).
- **Opening camera move (varied):** Lateral track along load path — Smooth lateral glide across the sweeping arc from chest stretch to overhead hug.
- **Opening motion graphic (varied):** Ghosted start-to-end silhouette trail — Thin dotted arc trail paints the hug-a-tree curve of the dumbbells on both sides.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
