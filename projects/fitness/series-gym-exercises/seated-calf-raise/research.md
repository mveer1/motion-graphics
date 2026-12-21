# Research Dossier — Seated Calf Raise (`seated-calf-raise`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Calves** · Target: **`48 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** What does bending the knee to 90 degrees actually change in a seated calf raise — and should you skip it?
- **Problem:** Lifters rely on seated calf raises alone thinking they build complete calves, or bounce knees wildly fast.
- **Core thesis:** Bending your knees slackens the big upper calf so your deep lower calf shares the work — treat seated raises as a calm bonus alongside standing calf raises, with the same 2-second bottom pause.
- **Mental model:** Slackening the top cable: bending the knee loosens the upper calf so the deep lower calf takes center stage.
- **Key takeaway:** Great bonus move — pair with standing and pause deep.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `kinoshita-2023-calf` | 2023 | controlled-trial | 14 adults | 12 weeks (2x/wk) | PMID:38156065 | Standing calf raise grew lateral (+12.4% vs +1.7%), medial (+9.2% vs +0.6%), and whole calf (+5.6% vs +2.1%) dramatically more than seated calf raise (MRI). |
| `arampatzis-2006-calf` | 2006 | acute-mechanistic | 22 men | Acute | PMID:15993886 | Bending the knee sharply (up to 110°) reduced gastrocnemius EMG potential during maximal plantarflexion, explaining why seated raises shift relative demand toward the deep soleus. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | kinoshita-2023-calf | s1, s2 | In 14 adults over 12 weeks (MRI), seated calf raise barely grew lateral (+1.7%) or medial (+0.6%) gastrocnemius, but grew the deep soleus similarly to standing (+2.9% vs +2.1%, p=0.410). | *"Seated raises barely grew the big upper calf — they mainly support the deep lower calf."* |
| `c2` | `moderate` | arampatzis-2006-calf | s2 | Bending the knee sharply decreases gastrocnemius activation potential during plantarflexion (n=22). | *"With knees bent at ninety degrees, the upper calf slackens out of the way."* |

### Conflicting Evidence & Nuances
- Because seated calf raises match standing for soleus growth (+2.9% vs +2.1%), they aren't 'bad' — just incomplete as your sole calf exercise.

### Do Not Claim (`MGL-010`)
- Do not claim seated calf raises do zero muscle building.
- Do not skip the standing calf raise comparison.

### Common Anti-Patterns (To Show & Fix Visually)
- Using seated calf raises as the only calf exercise
- Bouncing rapidly off the bottom
- Letting feet slip forward off the step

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
- **`assets/fitness/data/exercises.json` id:** `seated-calf-raise` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['soleus']` · secondary=`['gastrocnemius']`
- **`exercises3d.js` rig id:** `seatedcalf`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js X3.seatedcalf!
- **Opening camera move (varied):** Top-down dive tilt -> 3/4 — Dives gently over bent 90° knees settling into side view highlighting deep lower calf.
- **Opening motion graphic (varied):** Joint-angle arc sweep (90° bent knee) — Crisp geometric 90° angle mark on bent knee dims upper calf slightly and spotlights deep lower calf.
- **Caption lane (body):** `upper` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
