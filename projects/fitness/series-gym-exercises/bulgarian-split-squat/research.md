# Research Dossier — Bulgarian Split Squat (`bulgarian-split-squat`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Quads & Glutes** · Target: **`46 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How does one elevated back foot load the front hip so heavily compared with a two-legged squat?
- **Problem:** Lifters stand on a tightrope wobble with rear foot crammed too close, letting the front knee cave inward.
- **Core thesis:** Stand hip-width apart (railroad tracks, not a tightrope), rest your back laces lightly on a low bench, and drop straight down with your front knee tracking over your toes.
- **Mental model:** A single-leg powerhouse on railroad tracks: the back foot only balances — the front foot lifts almost everything.
- **Key takeaway:** Railroad tracks, light back foot, front knee straight.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `arakawa-2023-bss` | 2023 | acute-mechanistic | 8 men | Acute 3D kinetics | PMID:36542838 | Rear-foot-elevated (Bulgarian) split squat generated 44% greater hip extension moment at the bottom and 47% greater peak per leg than double-leg back squat at the same relative 10RM intensity. |
| `song-2023-stride` | 2023 | acute-mechanistic | 20 men | Acute | PMID:38026855 | Longer split-squat step length increased hip extension moment and glute/hamstring EMG with limited effect on knee-extensor moment; optimal general stride approximated leg length. |
| `williams-2021-bss` | 2021 | acute-mechanistic | 12 men | Acute | PMID:33332802 | Hip thrust elicited higher peak glute EMG than back squat (p=0.024) and split squat (p=0.016), though acute EMG does not always predict hypertrophy (see Plotkin 2023). |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `preliminary` | arakawa-2023-bss | s1, s2 | In 8 college rugby players at 10RM, rear-foot-elevated split squat produced 44% greater bottom hip-extension moment and 47% greater peak moment per leg than back squat. | *"Per leg, this single-leg move demands far more hip power than a regular back squat."* |
| `c2` | `moderate` | song-2023-stride | s3 | In 20 men across 4 step lengths, longer strides increased hip moment and glute/hamstring EMG with limited knee-extensor change. | *"Slightly longer stride leans into your glutes; slightly tighter feels more front-thigh."* |
| `c3` | `preliminary` | williams-2021-bss | s4 | Hip-thrust EMG exceeded split-squat EMG for glutes in 12 athletes — showing each lift brings a distinct loading angle. | *"Control every drive through your front heel and mid-foot."* |

### Conflicting Evidence & Nuances
- Arakawa 2023 (n=8 rugby players) measured acute 3D joint moments rather than long-term MRI muscle growth.

### Do Not Claim (`MGL-010`)
- Do not claim Bulgarian split squats double glute size over back squats.
- Do not force a massive stride that pinches the back hip flexor.

### Common Anti-Patterns (To Show & Fix Visually)
- Setting feet directly in line like a tightrope
- Pushing hard off the back bench foot
- Letting front knee wobble inward ('split-squat-valgus')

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
- **`assets/fitness/data/exercises.json` id:** `split-squat` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['quadriceps', 'gluteus-maximus']` · secondary=`['hamstrings']`
- **`exercises3d.js` rig id:** `split-squat`
- **Readiness status:** **`adapt-existing`**
- **Engineering note:** ADAPT EXISTING: exercises3d.js has 'split-squat' & 'split-squat-valgus' (flat rear foot). Elevate rear foot onto a low bench prop for true RFESS Bulgarian split squat!
- **Opening camera move (varied):** Subtle whip-pan snap -> settle — Crisp whip-pan settles at side profile showing elevated back foot, front shin, and slight torso lean.
- **Opening motion graphic (varied):** Joint-angle arc sweep (stride & trunk angle) — Subtle torso tilt line toggles upright (thigh bias) vs slight lean (glute bias) over the front leg.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
