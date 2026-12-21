# Research Dossier — Walking Lunge (`walking-lunge`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Quads & Glutes** · Target: **`41 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How do torso lean, stride width, and soft knee landing shift demand in a walking lunge?
- **Problem:** Lifters step straight onto a single balance line and slam their back knee hard into the floor while wobbling side to side.
- **Core thesis:** Step forward hip-width apart like railroad tracks, lower smoothly until your back knee kisses right above the floor, and push through your front foot into the next step.
- **Mental model:** Quiet train tracks across the floor: your torso chooses the focus — upright for thighs, slight lean for glutes.
- **Key takeaway:** Hip-width steps, soft landing, drive forward smooth.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `farrokhi-2008-lunge` | 2008 | acute-mechanistic | 10 adults | Acute | PMID:18591759 | Forward trunk lean during a forward lunge increased hip-extensor impulse plus glute and biceps femoris EMG compared to an upright trunk. |
| `muyor-2020-lunge` | 2020 | acute-mechanistic | 20 adults | Acute | PMID:32236133 | In forward lunges, vastus lateralis and medialis led EMG, followed by gluteus medius and maximus; concentric exceeded eccentric across all muscles. |
| `boudreau-2009-lunge` | 2009 | acute-mechanistic | 44 adults | Acute | PMID:19321909 | Documented progressive hip-muscle recruitment across step-up-and-over, lunge, and single-leg squat, highlighting gluteus medius stabilization demands. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | muyor-2020-lunge | s2 | In 20 active adults at 5RM, forward lunges elicited highest EMG in front thighs (vasti), followed by gluteus medius and maximus. | *"Walking lunges build strong legs plus side-hip balance on every stride."* |
| `c2` | `preliminary` | farrokhi-2008-lunge | s3 | In 10 adults, leaning the torso forward during lunges significantly raised hip-extensor impulse and glute/hamstring EMG vs staying bolt upright. | *"Tall torso leans toward thighs; slight lean shifts extra work into your glutes."* |
| `c3` | `moderate` | boudreau-2009-lunge | s4 | Lunges progressively recruit stabilizing hip muscles across single-leg drills (n=44). | *"Keeping feet hip-width apart makes your stride solid and steady."* |

### Conflicting Evidence & Nuances
- Farrokhi 2008 and Muyor 2020 studied stationary forward lunges — walking lunges add continuous forward momentum and deceleration.

### Do Not Claim (`MGL-010`)
- Do not tell people with painful knees to slam deep into hard floors.

### Common Anti-Patterns (To Show & Fix Visually)
- Crossing feet straight down a tightrope
- Slamming the trailing knee hard into the ground
- Rushing uncontrolled forward momentum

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
- **`assets/fitness/data/exercises.json` id:** `forward-lunge` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['quadriceps', 'gluteus-maximus']` · secondary=`['hamstrings']`
- **`exercises3d.js` rig id:** `forward-lunge`
- **Readiness status:** **`adapt-existing`**
- **Engineering note:** ADAPT EXISTING: exercises3d.js has stationary 'forward-lunge' — chain forward stepping ground-grid translation for continuous walking lunge!
- **Opening camera move (varied):** Lateral track along load path — Tracks steadily sideways alongside Tibi walking forward smoothly across the crisp floor grid.
- **Opening motion graphic (varied):** Equipment assembly / axis snap (railroad stride tracks) — Two thin parallel lane lines extend forward on the floor grid proving hip-width stepping instead of narrow crossing.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
