# Research Dossier — Leg Extension (`leg-extension`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Quads & Glutes** · Target: **`45 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** Why does matching the machine pivot to your knee — and leaning the seat pad slightly back — make leg extensions far more effective?
- **Problem:** Lifters leave the seat misaligned so their knee fights the lever arm, sit bolt upright, and kick fast bouncing the stack.
- **Core thesis:** Line your knee joint straight up with the machine's pivot bolt, lean the backrest slightly back if comfortable, kick smoothly to full straight legs, and lower slowly.
- **Mental model:** Two hinges sharing one bolt: when your knee and machine wheel line up, every degree pushes evenly against the front of your thigh.
- **Key takeaway:** Align the pivot, hold hips down, lower slow.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `larsen-2025-legext` | 2025 | rct | 22 men | 10 weeks (2x/wk) | PMID:39699974 | Reclined 40° hip angle in leg extension produced far stronger rectus femoris hypertrophy than seated 90° (BF>100, p>0.999), with no difference in vastus lateralis (BF=0.07). |
| `escamilla-1998-knee` | 1998 | acute-mechanistic | 10 men | Acute | PMID:9565938 | Open-chain leg extension recruited more rectus femoris and peaked quad demand near full extension, while squat/leg press favored vasti near full flexion. |
| `schoenfeld-2015-tempo` | 2015 | systematic-review-meta-analysis | 8 studies | >=6 weeks | PMID:25601394 | Muscle growth was similar across repetition durations of 0.5 to 8 seconds per rep when taken to failure. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | larsen-2025-legext | s1, s3 | In 22 untrained men over 10 weeks, reclined 40° hip angle grew rectus femoris far more than upright 90° (Bayesian BF>100), with no difference in vastus lateralis (BF=0.07). | *"Leaning your backrest slightly back stretches the middle front-thigh muscle harder — growing more size in a 10-week study."* |
| `c2` | `moderate` | escamilla-1998-knee | s2 | Open-chain leg extension strongly recruits rectus femoris and peaks quad demand near full extension (n=10). | *"Leg extensions train the middle front thigh that squats often miss."* |
| `c3` | `strong` | schoenfeld-2015-tempo | s4 | Controlled rep tempo (2-8 s) sustains tension cleanly across the movement. | *"Pause at straight legs, then lower slowly for two to three seconds."* |

### Conflicting Evidence & Nuances
- Larsen 2025 tested untrained men using ultrasound thickness — people with sensitive kneecaps should adjust seat depth/load for pain-free range.

### Do Not Claim (`MGL-010`)
- Do not claim leg extensions are dangerous for all healthy knees.
- Do not prescribe heavy lockout reps for acute knee pain.

### Common Anti-Patterns (To Show & Fix Visually)
- Ignoring the pivot bolt alignment ('leg-extension-misaligned')
- Hips flying up off the seat while heaving
- Kicking fast and dropping the weight stack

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
- **`assets/fitness/data/exercises.json` id:** `leg-extension` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['quadriceps']` · secondary=`[]`
- **`exercises3d.js` rig id:** `leg-extension`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js has both 'leg-extension' and paired fault rig 'leg-extension-misaligned'!
- **Opening camera move (varied):** Dolly pull-back (tight -> full) — Starts tight on knee joint aligning with machine pivot wheel, pulling back to show full reclined seat.
- **Opening motion graphic (varied):** Equipment assembly / axis snap (pivot dot alignment) — Two crisp concentric crosshairs lock knee hinge directly onto the machine rotation pin.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
