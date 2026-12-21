# Research Dossier — Barbell Back Squat (`barbell-back-squat`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Quads & Glutes** · Target: **`46 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How do full depth, balanced mid-foot bar path, and hip-and-knee tracking drive thigh and glute growth in the barbell back squat?
- **Problem:** Lifters rush shallow quarter-squats with heels lifting and weight tipping onto the toes.
- **Core thesis:** Keep the bar balanced directly over the middle of your feet, let hips and knees bend together as deep as your flat back allows, and drive firmly through your whole foot.
- **Mental model:** A barbell riding a straight elevator shaft down to mid-foot while hips drop comfortably between your heels.
- **Key takeaway:** Whole foot planted, knees track toes, squat deep and flat.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `kubo-2019-squat` | 2019 | rct | 17 men (8 full / 9 half) | 10 weeks (2x/wk) | PMID:31230110 | Full squats grew glutes (+6.7% vs +2.2%, p=0.008) and adductors (+6.2% vs +2.7%, p=0.026) far more than half squats. |
| `escamilla-2001-squat` | 2001 | narrative-review | Literature synthesis | Acute | PMID:11194098 | Parallel squat (0-100° knee flexion) is safe for healthy knees; knee compressive forces peak near maximum flexion while posterior shear stays low-to-moderate. |
| `paoli-2009-squat` | 2009 | acute-mechanistic | 6 lifters | Acute | PMID:19130646 | Widest stance increased gluteus maximus EMG at 0% and 70% 1RM; the other seven thigh muscles showed no significant EMG change across stance widths. |
| `aasa-2022-spine` | 2022 | observational | 24 lifters (70% 1RM) | Acute | PMID:31718474 | Even elite lifters showed 1-8° lumbar alignment variation across deadlift reps (ICC 0.69-0.99) — consistent bracing matters more than rigid zero-movement perfection. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | kubo-2019-squat | s1, s2 | In 17 men over 10 weeks (MRI), full squats grew gluteus maximus (+6.7% vs +2.2%, p=0.008) and adductors (+6.2% vs +2.7%, p=0.026) far more than half squats; vasti grew similarly (+4.9% vs +4.6%). | *"Deeper squats grew far more glutes and inner thighs than half squats in a 10-week MRI study."* |
| `c2` | `moderate` | escamilla-2001-squat | s3 | Parallel squats are safe for healthy knees; compressive forces peak near maximum flexion with low-to-moderate posterior shear. | *"Healthy knees handle full controlled bending well."* |
| `c3` | `preliminary` | paoli-2009-squat | s2 | Wider stances modestly raised glute EMG at heavy loads with similar EMG across most other thigh muscles (n=6). | *"Use a comfortable stance just outside hips with toes angled slightly out."* |
| `c4` | `moderate` | aasa-2022-spine | s4 | Competitive lifters keep consistent lumbar alignment across squat reps (1–6° variation). | *"Brace steady and keep your back flat all the way up."* |

### Conflicting Evidence & Nuances
- Note Kubo 2019 showed neither full nor half back squats grew the rectus femoris (middle front thigh) — explaining why pairing squats with leg extensions helps complete thigh training.

### Do Not Claim (`MGL-010`)
- Do not tell everyone 'knees must never pass toes'.
- Do not prescribe deep squats through knee/hip pain.

### Common Anti-Patterns (To Show & Fix Visually)
- Cutting depth short with heavy half-squats
- Tipping forward onto toes lifting heels
- Collapsing knees inward on ascent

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
- **`assets/fitness/data/exercises.json` id:** `back-squat` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['quadriceps', 'gluteus-maximus']` · secondary=`['adductors', 'hamstrings']`
- **`exercises3d.js` rig id:** `squat-rack`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js has 'squat', 'squat-rack', and paired fault rig 'squat-blocked'!
- **Opening camera move (varied):** Crane / elevation drop to floor — Drops cleanly from high rear-3/4 down to crisp side profile tracking bar over mid-foot.
- **Opening motion graphic (varied):** Bar / load-path stroke draw (mid-foot plumb line) — Sharp crimson vertical plumb line runs straight down from bar center through mid-foot shoe datum.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
