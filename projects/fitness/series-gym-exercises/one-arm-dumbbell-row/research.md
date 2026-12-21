# Research Dossier — One-Arm Dumbbell Row (`one-arm-dumbbell-row`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Back** · Target: **`44 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How does pulling in a slight arc toward the hip while resisting torso twist shape the one-arm dumbbell row?
- **Problem:** Lifters yank the dumbbell straight up toward their shoulder while twisting their ribs open to heave extra weight.
- **Core thesis:** Support your opposite hand solidly on the bench, keep your shoulders square to the floor, and sweep the dumbbell smoothly back toward your hip.
- **Mental model:** A pendulum sweeping to your pocket: square hips and shoulders hold the level table while your elbow swings back past your waist.
- **Key takeaway:** Square chest, sweep to your hip, full stretch down.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `fenwick-2009-row` | 2009 | acute-mechanistic | 7 men | Acute | PMID:19620925 | Standing bent-over row loaded the whole back symmetrically and created the highest spine stiffness, but also the largest lumbar spine load. |
| `fischer-2025-row` | 2025 | acute-mechanistic | 16 men | Acute | PMID:40513198 | Comparing full, upper-half, and lower-half ROM on prone barbell rows (2 s up / 2 s down): lat excitation was modestly higher in upper-half ROM (d=-0.58), while mid-trap peaked slightly higher in full/lower-half ROM. |
| `korakakis-2023-tech` | 2023 | narrative-review | Synthesis | Multi-week | PMID:38249086 | Recommends a range of motion emphasizing longer muscle lengths and a controlled 2-8 s rep tempo for hypertrophy. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `preliminary` | fenwick-2009-row | s2, s5 | In 7 men, single-arm rowing strongly challenged torso anti-rotation muscles compared with bilateral rowing. | *"One side works your back while your core fights to keep your chest square."* |
| `c2` | `preliminary` | fischer-2025-row | s4 | Upper-half and full row ranges recruit upper-back and lat musculature broadly when tempo stays controlled. | *"Lower all the way down to a smooth shoulder-blade stretch before pulling again."* |
| `c3` | `moderate` | korakakis-2023-tech | s3 | Controlled full range of motion emphasizes muscle lengthening across each rep. | *"Sweep smoothly without jerking off the bottom."* |

### Conflicting Evidence & Nuances
- Fenwick 2009 studied a standing 1-arm cable row (not bench-braced dumbbell); bench support lowers lumbar load further while preserving anti-twist demand.

### Do Not Claim (`MGL-010`)
- Do not claim one-arm rows completely remove lower-back force.
- Do not prescribe twisting the torso to 'get extra stretch' for beginners.

### Common Anti-Patterns (To Show & Fix Visually)
- Twisting chest open on every rep ('one-arm-row-twist')
- Pulling straight up into a bicep curl toward the armpit
- Dropping the weight without controlling the stretch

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
- **`assets/fitness/data/exercises.json` id:** `one-arm-row` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['latissimus-dorsi', 'rhomboids', 'trapezius']` · secondary=`['deltoid', 'biceps-brachii', 'brachialis']`
- **`exercises3d.js` rig id:** `one-arm-row`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js has both 'one-arm-row' and paired fault rig 'one-arm-row-twist'! Note V2 framing tip: side/3/4 az=248..274.
- **Opening camera move (varied):** Dolly pull-back (tight -> full) — Starts close on the flat back and dumbbell grip, pulls back to reveal full bench brace and arc pull.
- **Opening motion graphic (varied):** Ghosted start-to-end silhouette trail — Curved hairline arrow sweeps back in an arc toward the hip instead of vertical toward the shoulder.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
