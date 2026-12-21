# Research Dossier — Pull-Up (`pull-up`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Back** · Target: **`45 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How do grip width, hand orientation, and shoulder-blade initiation affect back recruitment during a pull-up?
- **Problem:** Lifters kick their legs, pull only halfway from bent arms, and shrug shoulders up into the ears instead of initiating with the upper back.
- **Core thesis:** Start every pull-up by pulling your shoulder blades down out of a full dead hang, driving your elbows toward your ribs until your chest meets the bar zone.
- **Mental model:** Two separate gears: shoulder blades slide down first, then elbows pull straight to your hips.
- **Key takeaway:** Dead hang, shoulders down first, elbows to your ribs.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `youdas-2010-pullup` | 2010 | acute-mechanistic | 25 adults | Acute | PMID:21068680 | Chin-ups recruited more biceps and chest, while pronated pull-ups recruited more lower trapezius. |
| `dickie-2017-pullup` | 2017 | acute-mechanistic | 19 men | Acute | PMID:28011412 | Overall shoulder-arm-forearm EMG was similar across pronated, supinated, neutral, and rope grips. |
| `ortega-2021-pullup` | 2021 | acute-mechanistic | 14 men | Acute | PMID:32669057 | Free grip width (~20% wider than shoulder-width) produced similar 1RM, reps-to-failure, and power-velocity profiles to shoulder-width grip. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | youdas-2010-pullup | s2 | In 25 adults, overhand pull-ups elicited greater lower-trapezius activity while chin-ups emphasized biceps and chest; rotating handles added no EMG edge. | *"Standard overhand pull-ups load your whole back without needing fancy twisting handles."* |
| `c2` | `moderate` | dickie-2017-pullup | s2, s3 | In 19 trained men, pronated grip produced higher middle-trapezius EMG than neutral grip, while overall shoulder-arm EMG stayed similar across grips. | *"Pick a comfortable overhand grip just outside your shoulders."* |
| `c3` | `moderate` | ortega-2021-pullup | s2 | In 14 trained men, free grip width (~20% wider than shoulders) gave similar 1RM and reps-to-failure to shoulder-width. | *"Ultra-wide grips aren't required — slightly outside shoulder width works great."* |

### Conflicting Evidence & Nuances
- Because bodyweight pull-ups demand full body mass, beginners build cleaner full-ROM strength using band-assisted pull-ups or lat pulldowns first.

### Do Not Claim (`MGL-010`)
- Do not claim wide grip builds a 'wider back' directly.
- Do not quote %MVIC numbers over 100% as percentages of max effort without caveats.

### Common Anti-Patterns (To Show & Fix Visually)
- Cutting off the bottom dead hang ('pull-up-short')
- Kipping or swinging legs for momentum
- Craning chin up while chest stays far below bar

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
- **`assets/fitness/data/exercises.json` id:** `pull-up` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['latissimus-dorsi', 'biceps-brachii', 'brachialis']` · secondary=`['trapezius', 'rhomboids', 'deltoid', 'pectoralis-major', 'brachioradialis']`
- **`exercises3d.js` rig id:** `pull-up`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js has both 'pull-up' and paired fault rig 'pull-up-short'!
- **Opening camera move (varied):** Crane / elevation drop to floor — Starts tight on hands grabbing the overhead bar and pulls down-back into crisp rear 3/4 view showing full hang.
- **Opening motion graphic (varied):** Kinetic split-mask title reveal — Razor-thin exercise name wipes cleanly up from an invisible baseline beside the vertical pull line.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
