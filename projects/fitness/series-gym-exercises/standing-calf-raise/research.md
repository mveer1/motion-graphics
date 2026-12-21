# Research Dossier — Standing Calf Raise (`standing-calf-raise`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Calves** · Target: **`46 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** Why do straight knees and a real pause in the deep bottom stretch make standing calf raises grow calves dramatically faster?
- **Problem:** Lifters bounce briskly off their Achilles tendon at the bottom, never pausing in the deep stretch where growth happens.
- **Core thesis:** Keep your knees straight (not locked violently), drop heels smoothly below step level, pause two full seconds to kill the bounce, then rise tall through your big toe.
- **Mental model:** A pogo stick vs a muscle lift: bouncing uses your rubber-band tendon; pausing at the bottom forces your calf muscle to lift.
- **Key takeaway:** Straight knees, pause at the bottom, rise tall.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `kinoshita-2023-calf` | 2023 | controlled-trial | 14 adults | 12 weeks (2x/wk) | PMID:38156065 | Standing calf raise grew lateral (+12.4% vs +1.7%), medial (+9.2% vs +0.6%), and whole calf (+5.6% vs +2.1%) dramatically more than seated calf raise (MRI). |
| `kassiano-2023-calf` | 2023 | rct | 42 women (3 groups) | 8 weeks (3x/wk) | PMID:37015016 | Bottom stretched-half calf raises (-25° to 0°) grew medial gastrocnemius +15.2% vs +6.7% full ROM vs +3.4% top-half (+14.9% vs +6.2% lateral). |
| `arampatzis-2006-calf` | 2006 | acute-mechanistic | 22 men | Acute | PMID:15993886 | Bending the knee sharply (up to 110°) reduced gastrocnemius EMG potential during maximal plantarflexion, explaining why seated raises shift relative demand toward the deep soleus. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | kinoshita-2023-calf | s1, s2 | In 14 adults over 12 weeks (MRI), standing calf raise grew lateral gastrocnemius (+12.4% vs +1.7%), medial (+9.2% vs +0.6%), and whole calf (+5.6% vs +2.1%) vastly more than seated; soleus matched (+2.1% vs +2.9%). | *"Straight-knee standing raises beat seated raises dramatically for overall calf growth."* |
| `c2` | `moderate` | kassiano-2023-calf | s3 | In 42 young women over 8 weeks, bottom stretched-half calf raises (-25° to 0°) grew medial gastrocnemius +15.2% vs +6.7% full ROM vs +3.4% top-half. | *"That deep bottom stretch is the single most valuable zone of the rep."* |
| `c3` | `moderate` | arampatzis-2006-calf | s2 | Straight knees preserve tension across the big upper calf muscle compared with sharply bent knees (n=22). | *"Keep your knees straight and steady without bending mid-rep."* |

### Conflicting Evidence & Nuances
- Note Kinoshita 2023 used untrained adults and Kassiano 2023 used young women on horizontal leg-press calf raises; still, both point clearly to long-length straight-knee loading.

### Do Not Claim (`MGL-010`)
- Do not claim seated calf raises are completely useless (they still train the deep lower calf).
- Do not claim bouncing builds stronger calves faster.

### Common Anti-Patterns (To Show & Fix Visually)
- Fast elastic bouncing off the bottom
- Cutting heel drop flat at floor level with zero stretch
- Rolling outward off the big toe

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
- **`assets/fitness/data/exercises.json` id:** `calf-raise` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['gastrocnemius', 'soleus']` · secondary=`['tibialis-anterior']`
- **`exercises3d.js` rig id:** `calfraise`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js X3.calfraise (pair with straight-knee step edge elevation!).
- **Opening camera move (varied):** Low-angle push-in — Pushes straight into ankle and heel dropping below step datum into deep calf stretch.
- **Opening motion graphic (varied):** Hairline tempo bar / rep tick (2 s bottom pause) — Crisp hairline bar marks slow 3 s lower, 2 s dead-stop stretch below step, and brisk rise.
- **Caption lane (body):** `upper` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
