# Research Dossier — Hanging Leg Raise (`hanging-leg-raise`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Core** · Target: **`46 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** Why does curling your pelvis toward your ribs turn hanging leg raises from a hip-flexor swing into a real ab exercise?
- **Problem:** Lifters swing straight legs to hip height with a flat lower back, letting hip flexors and momentum do virtually all the lifting.
- **Core thesis:** Pause dead-still at the bottom, then curl your tailbone and knees up toward your chest — rounding your lower spine gently on purpose to squeeze your abs.
- **Mental model:** Show the camera your pockets: lifting legs stops at the hips; rolling your tailbone up actually works your abs.
- **Key takeaway:** No swing, curl your hips up, lower slowly.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `escamilla-2006-abs` | 2006 | acute-mechanistic | 21 adults | Acute | PMID:16649890 | Hanging knee-up (with straps), roll-out, and inclined reverse crunch generated top upper/lower abs and oblique EMG. |
| `escamilla-2010-abs` | 2010 | acute-mechanistic | 18 adults | Acute | PMID:20436242 | Swiss ball roll-out and pike elicited the strongest abs and oblique EMG while keeping lumbar paraspinal load under 10% MVIC. |
| `oliva-2020-core-rev` | 2020 | systematic-review | PRISMA review (2012-2020) | Acute | PMID:32560185 | Free-weight exercises produced the highest rectus abdominis, external oblique, and erector spinae EMG; core stability drills led internal oblique activity. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | escamilla-2006-abs | s1, s2 | In 21 adults, hanging knee-up (with straps) produced among the highest upper/lower rectus abdominis and oblique EMG — while also heavily recruiting the front hip flexor (rectus femoris). | *"Hanging raises hammer your abs hard — though your hip flexors always help lift your legs."* |
| `c2` | `moderate` | escamilla-2010-abs | s3 | Controlled anti-swing trunk flexion challenges abs strongly with low paraspinal demand (n=18). | *"Kill the swing at the bottom and move smoothly."* |
| `c3` | `moderate` | oliva-2020-core-rev | s4 | Core stability and loaded trunk exercises complement each other well across programs. | *"Lower slowly until your body hangs quietly still before rep two."* |

### Conflicting Evidence & Nuances
- Escamilla 2006 tested hanging knee-ups with arm straps (not free grip); grip strength may limit beginners until using bent-knee reps or straps.

### Do Not Claim (`MGL-010`)
- Do not claim hanging raises train ONLY 'lower abs' completely separate from upper abs.
- Do not claim hip-flexor recruitment is bad — explain curling adds ab work.

### Common Anti-Patterns (To Show & Fix Visually)
- Swinging back and forth like a pendulum
- Stopping strictly at 90° with zero pelvis curl
- Dropping legs rapidly from top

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
- **`assets/fitness/data/exercises.json` id:** `hanging-leg-raise` (present: `NO — needs entry`)
- **Recorded muscles (`exercises.json`):** primary=`TBD` · secondary=`TBD`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`needs-new`**
- **Engineering note:** NEEDS NEW 3D RIG: adapt overhead bar hang from X3.pull-up with pelvis curl / knee-to-chest animation (missing from exercises.json & exercises3d.js).
- **Opening camera move (varied):** Crane / elevation drop to floor — Drops from high grip on pull-up bar into crisp side profile highlighting pelvis curling upward.
- **Opening motion graphic (varied):** Joint-angle arc sweep (pelvis curl vs hip swing) — Crimson arc highlights lower spine rounding gently upward (curl!) vs straight hip hinge line fading out.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
