# Research Dossier — Standing Dumbbell Curl (`standing-dumbbell-curl`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Biceps** · Target: **`41 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How do palm supination, pinned elbows, and full bottom extension maximize biceps work during standing dumbbell curls?
- **Problem:** Lifters swing their lower back and drift elbows far forward, letting shoulders and momentum steal the curl.
- **Core thesis:** Pin your elbows quietly beside your ribs, turn your palms up smoothly as you lift, and straighten your arms all the way down for a full stretch.
- **Mental model:** A door hinge glued to your ribs: only your forearm swings up while your shoulder and lower back stay frozen.
- **Key takeaway:** Elbows quiet, palms up, slow all the way down.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `coratella-2023-grip` | 2023 | acute-mechanistic | 10 men | Acute | PMID:36976950 | Supinated grip produced higher concentric biceps excitation (+19% vs pronated, +12% vs neutral) and slightly more brachioradialis excitation than pronated/neutral. |
| `pedrosa-2023-curl` | 2023 | rct | 19 women (within-person) | 8 weeks (3x/wk) | PMID:36828324 | Training the initial lengthened half (0-68°) of preacher curl produced greater distal biceps growth (70% humerus) and greater full-ROM 1RM strength gain than the top half (68-135°). |
| `oliveira-2009-inc` | 2009 | acute-mechanistic | 22 adults | Acute | PMID:24150552 | Standing dumbbell curl and incline dumbbell curl maintained biceps long-head EMG across the full range, whereas preacher curl peaked early and dropped off at the top. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `preliminary` | coratella-2023-grip | s2, s3 | In 10 bodybuilders at 8RM, supinated grip produced higher concentric biceps EMG than pronated (+19%) and neutral (+12%) grips. | *"Turning your palms upward puts your biceps in their strongest pulling line."* |
| `c2` | `moderate` | pedrosa-2023-curl | s4 | In 19 young women over 8 weeks, training the lengthened initial half (0-68°) of preacher curls produced greater distal biceps growth and full-ROM 1RM than the top half (68-135°). | *"Don't skip the bottom — straighten your arms smoothly on every rep."* |
| `c3` | `moderate` | oliveira-2009-inc | s3 | Standard dumbbell curls keep strong biceps demand across the range when elbows stay steady (n=22). | *"Pin your upper arms beside your ribs so momentum can't steal the work."* |

### Conflicting Evidence & Nuances
- Pedrosa 2023 studied seated preacher curls in untrained women; still, full ROM including the stretched bottom is broadly supported for curls.

### Do Not Claim (`MGL-010`)
- Do not claim turning your pinky up creates a taller 'biceps peak' shape.
- Do not quote acute EMG differences as guaranteed hypertrophy percentages.

### Common Anti-Patterns (To Show & Fix Visually)
- Swinging hips/lower back to launch the dumbbells
- Letting elbows swing far forward turning curls into front raises
- Cutting the bottom short with bent elbows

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
- **`assets/fitness/data/exercises.json` id:** `dumbbell-curl` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['biceps-brachii', 'brachialis']` · secondary=`['brachioradialis', 'forearm-flexors']`
- **`exercises3d.js` rig id:** `curl`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js X3.curl!
- **Opening camera move (varied):** Dolly pull-back (tight -> full) — Starts tight on elbow pinned at side and turning palm, pulls back to full standing posture.
- **Opening motion graphic (varied):** Joint-angle arc sweep (elbow flexion) — Razor-clean elbow angle arc traces full range from straight arm down through top squeeze.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
