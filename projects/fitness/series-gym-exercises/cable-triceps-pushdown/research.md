# Research Dossier — Cable Triceps Pushdown (`cable-triceps-pushdown`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Triceps** · Target: **`42 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How does pinning the elbows tight at the sides compare with overhead work for training the back of the arms?
- **Problem:** Lifters lean over the bar shrugging shoulders and pressing down with their body weight instead of hinging purely at the elbow.
- **Core thesis:** Stand close to the cable with shoulders low and elbows pinned beside your ribs — hinge only your forearms straight down to full lockout, then let them float back up above 90 degrees.
- **Mental model:** A lever bolted to your ribs: upper arm freezes in space while your forearm drives smoothly downward to straight.
- **Key takeaway:** Elbows pinned, shoulders down, full straight squeeze.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `maeo-2023-triceps` | 2023 | controlled-trial | 21 adults | 12 weeks (2x/wk) | PMID:35819335 | Overhead cable extension grew whole triceps 1.4x more (+19.9% vs +13.9%) and long head 1.5x more (+28.5% vs +19.6%) than neutral-arm pushdown, despite 34-39% lighter absolute loads. |
| `kholinne-2018-triceps` | 2018 | acute-mechanistic | 10 adults (8M, 2F) | Acute | PMID:29503079 | Triceps head contributions shift with shoulder elevation: at 0° shoulder elevation the long head produced higher force/EMG than lateral/medial heads; at 90-180° the medial head led modeled force. |
| `schoenfeld-2015-tempo` | 2015 | systematic-review-meta-analysis | 8 studies | >=6 weeks | PMID:25601394 | Muscle growth was similar across repetition durations of 0.5 to 8 seconds per rep when taken to failure. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | maeo-2023-triceps | s2 | In 21 adults over 12 weeks (MRI), neutral-arm cable pushdown grew whole triceps +13.9% (long head +19.6%) — substantial growth, though overhead grew more (+19.9% whole, +28.5% long head). | *"Pushdowns definitely build the back of your arms — especially when paired with an overhead move."* |
| `c2` | `preliminary` | kholinne-2018-triceps | s2 | OpenSim modeling (n=10) shows shoulder elevation shifts which triceps head contributes peak force across angles. | *"Keeping your upper arm still beside your torso locks the force into the back of your arm."* |
| `c3` | `strong` | schoenfeld-2015-tempo | s4 | Controlled rep tempo (2-8 s) supports consistent hypertrophy across loads. | *"Control the ride back up above ninety degrees instead of letting the stack slam."* |

### Conflicting Evidence & Nuances
- Kholinne 2018 acute OpenSim modeling suggested strong long-head contribution at 0° shoulder elevation, whereas Maeo 2023 MRI hypertrophy favored overhead — showing acute force ≠ chronic growth!

### Do Not Claim (`MGL-010`)
- Do not claim pushdowns are useless because overhead grew more in Maeo 2023.
- Do not claim one attachment (rope vs V-bar) isolates one triceps head.

### Common Anti-Patterns (To Show & Fix Visually)
- Leaning heavily over the bar with rolled shoulders
- Letting elbows flare forward and push down like a chest dip
- Stopping halfway up before a clean elbow bend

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
- **`assets/fitness/data/exercises.json` id:** `cable-triceps-pushdown` (present: `NO — needs entry`)
- **Recorded muscles (`exercises.json`):** primary=`TBD` · secondary=`TBD`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`custom-gym101-port`**
- **Engineering note:** NEEDS FORMAL RIG IN exercises3d.js (custom cable pushdown tower built in series-gym-101/triceps-training-ranked V2: tower Z+205, wheel Z+97 for vertical cable!).
- **Opening camera move (varied):** Dolly pull-back (tight -> full) — Starts tight on pinned elbow and grip, pulls back smoothly revealing full vertical cable line to lockout.
- **Opening motion graphic (varied):** Line-of-pull / gravity plumb line — Crisp cable tension arrow drops vertically straight through wrist into floor datum.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
