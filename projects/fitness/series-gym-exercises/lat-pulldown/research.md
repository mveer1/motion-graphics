# Research Dossier — Lat Pulldown (`lat-pulldown`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Back** · Target: **`46 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** Does grip width matter on lat pulldowns, and how much torso lean keeps the pull vertical on the lats instead of swinging?
- **Problem:** Lifters lean way back turning the pulldown into a sloppy rowing swing, letting momentum yank the bar to the stomach.
- **Core thesis:** Hold a slight steady lean with a comfortable 1–1.5× shoulder-width grip, drive elbows straight down toward your pockets, and keep your torso still.
- **Mental model:** A vertical cable elevator: your chest stays steady and tilted just enough for the bar to clear your nose cleanly.
- **Key takeaway:** Slight steady lean, elbows straight down, bar to your upper chest.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `andersen-2014-lat` | 2014 | acute-mechanistic | 15 men | Acute | PMID:24662157 | Narrow (1x) and medium (1.5x shoulder width) grips allowed heavier 6RM loads (~80 kg) than wide grip (2x, 77.3 kg, p=0.02). |
| `signorile-2002-lat` | 2002 | acute-mechanistic | 10 men | Acute | PMID:12423182 | Wide-grip front (anterior) lat pulldown elicited higher latissimus EMG than wide behind-the-neck, close, or supinated grips in both lifting and lowering phases. |
| `snyder-2009-lat` | 2009 | acute-mechanistic | 8 women | Acute | PMID:19826307 | Verbal coaching cues significantly raised latissimus EMG (p=0.005) during wide-grip lat pulldown without significantly reducing biceps activity (no true 'isolation'). |
| `doma-2013-lat` | 2013 | acute-mechanistic | Cross-over | Acute | PMID:24245055 | Chin-ups recruited more biceps and lower-back stabilizers concentrically than lat pulldowns, while both strongly loaded the lats. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | andersen-2014-lat | s2 | In 15 men at 6RM, narrow (1×) and medium (1.5×) biacromial grips allowed heavier loads (~80 kg) than wide grip (2×, 77.3 kg, p=0.02) with similar overall lat EMG. | *"A medium grip about one and a half times shoulder width handles load well and matches wider grips."* |
| `c2` | `preliminary` | signorile-2002-lat | s2 | One earlier study (10 men) reported higher lat EMG with wide-anterior grip vs close/behind-neck — showing evidence on grip width has nuances. | *"Pull in front of your face, never behind your neck."* |
| `c3` | `preliminary` | snyder-2009-lat | s3 | Verbal technique cues raised latissimus EMG in 8 novice women during pulldowns without shutting off the biceps. | *"Lead the pull with your elbows instead of just yanking with your hands."* |
| `c4` | `moderate` | doma-2013-lat | s4 | Both pulldowns and chin-ups strongly recruit the sides of the back, with seated pads keeping lower-back demand low. | *"Control the ride back up to a full overhead stretch."* |

### Conflicting Evidence & Nuances
- Signorile 2002 (n=10) favored wide-front grip, whereas Andersen 2014 (n=15) found similar overall lat activation across 1–2× shoulder width with better load on narrow/medium grips.

### Do Not Claim (`MGL-010`)
- Do not claim one grip width 'isolates' lower lats.
- Do not recommend behind-the-neck pulldowns.

### Common Anti-Patterns (To Show & Fix Visually)
- Swinging back past 45 degrees ('lat-pulldown-swing')
- Pulling behind the neck
- Letting shoulders stay shrugged up at the start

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
- **`assets/fitness/data/exercises.json` id:** `lat-pulldown` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['latissimus-dorsi']` · secondary=`['teres-major', 'biceps-brachii', 'brachialis', 'rhomboids', 'trapezius', 'deltoid']`
- **`exercises3d.js` rig id:** `lat-pulldown`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js has both 'lat-pulldown' and paired fault rig 'lat-pulldown-swing'!
- **Opening camera move (varied):** Fast 3/4 orbit settle — Orbits from front-side into crisp rear 3/4 showing the straight cable line and back muscles working.
- **Opening motion graphic (varied):** Line-of-pull / gravity plumb line — Crisp hairline vertical vector traces the cable right down to the upper chest.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
