# Research Dossier — Chest Dip (`chest-dip`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Chest** · Target: **`44 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How do forward lean and controlled bottom depth shape chest vs triceps demand and shoulder safety during parallel-bar dips?
- **Problem:** Lifters stay bolt upright with shrugging shoulders, or plunge far below parallel until the front of the shoulder stretches uncomfortably.
- **Core thesis:** A gentle forward torso lean shifts work toward your lower chest, while keeping shoulders packed down and stopping where elbows hit roughly 90 degrees protects your joints.
- **Mental model:** Forward lean angles the push across your chest; upright keeps it vertical along your arms.
- **Key takeaway:** Lean forward gently, keep shoulders down, and stop at controlled depth.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `mckenzie-2022-dip` | 2022 | acute-mechanistic | 13 men | Acute 4 reps | PMID:36293792 | Bench dips required greater shoulder extension range and lower peak triceps activation (0.83 mV) than bar dips (1.04 mV) and ring dips (1.05 mV). |
| `carek-1998-dip-risk` | 1998 | other | 1 case + review | Acute injury | PMID:9526877 | Documents pectoralis major rupture during weighted parallel bar dips as a rare but reported injury mechanism, highlighting caution with heavy deep shoulder extension. |
| `korakakis-2023-tech` | 2023 | narrative-review | Synthesis | Multi-week | PMID:38249086 | Recommends a range of motion emphasizing longer muscle lengths and a controlled 2-8 s rep tempo for hypertrophy. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `preliminary` | mckenzie-2022-dip | s2 | In 13 experienced men, parallel-bar dips elicited higher peak triceps activation (1.04 mV) than bench dips (0.83 mV) without the extreme shoulder extension forced by bench dips. | *"Bar dips give strong chest and arm work with a cleaner shoulder path than bench dips."* |
| `c2` | `preliminary` | carek-1998-dip-risk | s3, s5 | Case literature documents rare pectoralis major tears during deep, heavily weighted parallel-bar dips — supporting controlled, pain-free bottom depth. | *"Avoid forcing ultra-deep weighted drops past your shoulder's comfort."* |
| `c3` | `moderate` | korakakis-2023-tech | s4 | Controlled full range of motion supports hypertrophy when matched to individual joint tolerance. | *"Control every lower and pause before pressing back up."* |

### Conflicting Evidence & Nuances
- Exact forward-lean angle (often coached 15–30°) comes from applied biomechanics rather than chronic hypertrophy RCTs comparing lean angles directly.

### Do Not Claim (`MGL-010`)
- Do not diagnose shoulder impingement or claim dips always injure shoulders.
- Do not prescribe weighted dips for beginners.

### Common Anti-Patterns (To Show & Fix Visually)
- Shrugging shoulders up toward ears at the bottom
- Dropping rapidly into extreme shoulder extension
- Staying bolt upright when aiming to bias chest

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
- **`assets/fitness/data/exercises.json` id:** `dip` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['triceps-brachii', 'pectoralis-major', 'deltoid']` · secondary=`['serratus-anterior', 'trapezius']`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`custom-gym101-port`**
- **Engineering note:** NEEDS FORMAL RIG IN exercises3d.js (dip rails were custom-built in series-gym-101/triceps-training-ranked V2 at x=±100, y=390; adapt torso forward lean for chest dip).
- **Opening camera move (varied):** Low-angle push-in — Pushes gently upward from below parallel bars showing the forward chest lean and shoulder line.
- **Opening motion graphic (varied):** Joint-angle arc sweep (torso lean) — Crisp protractor arc sweeps from upright 0° to a gentle forward lean against a vertical plumb line.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
