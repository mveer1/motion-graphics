# Research Dossier — Goblet Squat (`goblet-squat`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Quads & Glutes** · Target: **`44 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** Why does holding a single weight in front of your chest naturally make squatting deeper and more upright?
- **Problem:** Beginners fold forward and tip backward trying to balance a bar on their back before learning clean squat depth.
- **Core thesis:** Cup one weight tight against your chest — the front counterweight naturally keeps your torso tall and lets your hips drop deep between your knees.
- **Mental model:** A front counterweight on a seesaw: holding weight in front pulls your chest tall so your hips can sink cleanly down.
- **Key takeaway:** Weight tight to chest, elbows inside knees, stand tall.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `collins-2021-goblet` | 2021 | acute-mechanistic | 32 adults (16M, 16F) | Acute | PMID:34341315 | Goblet squat produced greater quadriceps EMG and vertical ground reaction force than landmine squat, making it a strong upright quad-focused squat pattern. |
| `yavuz-2015-squat` | 2015 | acute-mechanistic | 12 adults | Acute | PMID:25630691 | Back squat involved significantly more forward trunk lean than front squat, while front squat elicited higher vastus medialis EMG during ascent with similar knee kinematics. |
| `kubo-2019-squat` | 2019 | rct | 17 men (8 full / 9 half) | 10 weeks (2x/wk) | PMID:31230110 | Full squats grew glutes (+6.7% vs +2.2%, p=0.008) and adductors (+6.2% vs +2.7%, p=0.026) far more than half squats. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | collins-2021-goblet | s2 | In 32 adults (16M, 16F), goblet squats produced higher quadriceps EMG and vertical force than landmine squats. | *"Goblet squats hit the front of your thighs hard with a super friendly setup."* |
| `c2` | `moderate` | yavuz-2015-squat | s3 | Anterior-loaded squats naturally maintain a more upright torso than back squats (n=12). | *"Holding the weight in front balances your hips so your chest stays tall."* |
| `c3` | `moderate` | kubo-2019-squat | s4 | Full controlled squat depth recruits glutes and inner thighs more strongly than shallow squats. | *"Drop deep smoothly with elbows grazing inside your knees."* |

### Conflicting Evidence & Nuances
- Because your arms/upper back eventually fatigue holding the bell, goblet squats naturally cap total load compared with barbell back squats.

### Do Not Claim (`MGL-010`)
- Do not claim goblet squats completely replace heavy barbell squats for maximal strength.

### Common Anti-Patterns (To Show & Fix Visually)
- Holding the dumbbell out far in front of the body
- Letting elbows wing out wide instead of hugging ribs
- Bouncing off calves with rounded back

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
- **`assets/fitness/data/exercises.json` id:** `goblet-squat` (present: `NO — needs entry`)
- **Recorded muscles (`exercises.json`):** primary=`TBD` · secondary=`TBD`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`needs-new`**
- **Engineering note:** NEEDS NEW 3D RIG: adapt X3.squat holding one vertical dumbbell/kettlebell cupped cleanly at chest height (missing from exercises.json & exercises3d.js).
- **Opening camera move (varied):** Fast 3/4 orbit settle — Orbits from front around to crisp 3/4 highlighting the upright torso counterbalance.
- **Opening motion graphic (varied):** Line-of-pull / gravity plumb line — Front chest weight acts as a live counterbalance arrow letting hips sink deep between knees.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
