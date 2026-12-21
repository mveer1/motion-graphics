# Research Dossier — Dead Bug (`dead-bug`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Core** · Target: **`45 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How does keeping your lower back gently flat on the mat make the dead bug a serious core control drill?
- **Problem:** People flap opposite arms and legs quickly while their lower back peels far off the floor turning the drill into zero tension.
- **Core thesis:** Glue your lower back gently flat against the mat first, exhale smoothly, and reach opposite arm and leg slowly out only as far as your back stays completely glued down.
- **Mental model:** A light switch under your lower back: keep the mat pressed flat without letting a hand slip underneath while arms and legs stretch long.
- **Key takeaway:** Back glued flat, move slow, exhale long.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `kim-2016-deadbug` | 2016 | observational | 10 men | Acute | PMID:27317910 | Graded 5-level lumbar stabilization drills (curl-up, dead bug, Superman, bird dog) scaled trunk muscle EMG progressively with intensity level (p<0.05). |
| `tsartsapakis-2024-core` | 2024 | observational | 44 adults | Acute | PMID:38651428 | Ultrasound muscle thickness across 7 stability drills (including dead bug, plank, bird dog) increased more with gentle abdominal hollowing than maximal bracing on deep TrA/IO/multifidus. |
| `oliva-2020-core-rev` | 2020 | systematic-review | PRISMA review (2012-2020) | Acute | PMID:32560185 | Free-weight exercises produced the highest rectus abdominis, external oblique, and erector spinae EMG; core stability drills led internal oblique activity. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `preliminary` | kim-2016-deadbug | s2, s3 | In 10 healthy men, graded lumbar stabilization drills including the dead bug increased trunk muscle EMG progressively with intensity level (p<0.05). | *"The slower and farther you reach with control, the harder your core works."* |
| `c2` | `moderate` | tsartsapakis-2024-core | s2 | In 44 healthy adults (ultrasound), floor drills including dead bug thickened deep abdominal stabilizers — gentle abdominal control beat frantic tension. | *"Exhale gently and flatten your lower back — calm control beats brute strain."* |
| `c3` | `moderate` | oliva-2020-core-rev | s4 | Core stability drills complement free-weight strength training nicely across programs. | *"Great warm-up or core finisher for beginners and lifters alike."* |

### Conflicting Evidence & Nuances
- Dead bug studies measure acute EMG or ultrasound thickness — they teach anti-extension control rather than replacing progressive loaded ab flexion for maximal muscle size.

### Do Not Claim (`MGL-010`)
- Do not claim dead bugs cure lower-back pain or disc injuries.
- Do not prescribe exact medical rehab protocols.

### Common Anti-Patterns (To Show & Fix Visually)
- Flapping arms and legs rapidly
- Letting a big arch open under the lower back
- Holding breath tightly during the reach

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
- **`assets/fitness/data/exercises.json` id:** `dead-bug` (present: `NO — needs entry`)
- **Recorded muscles (`exercises.json`):** primary=`TBD` · secondary=`TBD`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`needs-new`**
- **Engineering note:** NEEDS NEW 3D RIG: supine floor-mat pose with alternating opposite arm/leg reach keeping lower back flat (missing from exercises.json & exercises3d.js).
- **Opening camera move (varied):** Fast 3/4 orbit settle — Smooth low orbit along floor mat settling dead-side to expose the gap under the lower back.
- **Opening motion graphic (varied):** Line-of-pull / gravity plumb line (lumbar mat seal) — Crisp emerald contact line pins lower back flat to floor mat, flashing crimson gap if arch opens.
- **Caption lane (body):** `upper` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
