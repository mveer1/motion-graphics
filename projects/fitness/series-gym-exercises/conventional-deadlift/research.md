# Research Dossier — Conventional Deadlift (`conventional-deadlift`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Hamstrings & Posterior Chain** · Target: **`48 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How do bar-over-midfoot setup, pulling the slack out, and pushing the floor away separate a clean conventional deadlift from a rounded yank?
- **Problem:** Lifters set the bar too far ahead over their toes and yank furiously off the floor, rounding their lower back instantly.
- **Core thesis:** Park the bar straight over mid-foot, take the slack out gently until your arms feel taut and back locks flat, then push the floor straight away keeping the bar brushing your legs.
- **Mental model:** A leg press into the floor first, then a hip finish: push down with your feet while keeping the bar shaved against your shins.
- **Key takeaway:** Bar over mid-foot, take slack out, push the floor away.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `martin-2020-dl-rev` | 2020 | systematic-review | PRISMA review | Acute | PMID:32107499 | Across deadlift variants, lower-back extensors and quads showed higher EMG amplitude than glutes and hamstrings; RDL shifted load off the lower back relative to conventional deadlift. |
| `aasa-2022-spine` | 2022 | observational | 24 lifters (70% 1RM) | Acute | PMID:31718474 | Even elite lifters showed 1-8° lumbar alignment variation across deadlift reps (ICC 0.69-0.99) — consistent bracing matters more than rigid zero-movement perfection. |
| `lockie-2018-dl` | 2018 | acute-mechanistic | 31 adults | Acute 1RM | PMID:28394830 | Conventional straight-bar deadlift involved 22% longer bar travel and more mechanical work than high-handle hex-bar deadlift, though lifters lifted heavier total loads on the hex bar (154.5 vs 134.7 kg). |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | martin-2020-dl-rev | s2 | Systematic review confirms deadlifts strongly recruit lower-back extensors and quadriceps alongside glutes and hamstrings — while RDL shifts relatively less load to the lower back. | *"Conventional deadlifts work your whole backside AND the front of your thighs together."* |
| `c2` | `moderate` | aasa-2022-spine | s3, s5 | In 24 competitive lifters at 70% 1RM, lumbar alignment stayed consistent across reps (1-8° variation) — favoring solid bracing. | *"Lock a flat, consistent brace before the plates leave the ground."* |
| `c3` | `moderate` | lockie-2018-dl | s4 | Conventional straight-bar deadlift involves longer bar travel and more work than high-handle hex-bar deadlift (n=31). | *"Drive straight upward until hips finish tall — never lean way back."* |

### Conflicting Evidence & Nuances
- Note 'deadlift' vs 'Romanian deadlift': conventional starts every rep from the floor with more knee bend and quad contribution; RDL starts standing with softer still knees.

### Do Not Claim (`MGL-010`)
- Do not tell beginners to hyperextend backward at lockout.
- Do not claim rounding guarantees instant injury at light loads — frame as bracing efficiency.

### Common Anti-Patterns (To Show & Fix Visually)
- Starting with bar drifting ahead over toes
- Jerking violently off the floor ('deadlift-rounded')
- Hyperextending backward at the top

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
- **`assets/fitness/data/exercises.json` id:** `deadlift` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['gluteus-maximus', 'hamstrings', 'quadriceps']` · secondary=`['erector-spinae', 'adductors']`
- **`exercises3d.js` rig id:** `deadlift`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js has both 'deadlift' and paired fault rig 'deadlift-rounded'!
- **Opening camera move (varied):** Crane / elevation drop to floor — Drops cleanly down toward the barbell over mid-foot settling into crisp true-side profile.
- **Opening motion graphic (varied):** Bar / load-path stroke draw (mid-foot vertical line) — Razor-straight crimson plumb line drops from bar hugging shins right over mid-foot shoe center.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
