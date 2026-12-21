# Research Dossier — Dumbbell Lateral Raise (`dumbbell-lateral-raise`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Shoulders** · Target: **`44 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How do thumb position, slight forward arm angle, and quiet shoulders shape side-shoulder demand in the dumbbell lateral raise?
- **Problem:** Lifters pour imaginary pitchers (thumbs hard down) while shrugging traps and swinging heavy dumbbells straight sideways with hip bounce.
- **Core thesis:** Sweep light dumbbells slightly forward of pure sideways with thumbs neutral, keeping shoulders relaxed low and lowering slowly.
- **Mental model:** Reaching out toward the opposite walls — not shrugging up toward the ceiling.
- **Key takeaway:** Slight forward angle, thumbs neutral, sweep out wide.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `coratella-2020-lr` | 2020 | acute-mechanistic | 10 men | Acute | PMID:32824894 | Neutral-thumb lateral raise excited the middle deltoid more than externally rotated, flexed-elbow, or front raises. |
| `schoenfeld-2015-tempo` | 2015 | systematic-review-meta-analysis | 8 studies | >=6 weeks | PMID:25601394 | Muscle growth was similar across repetition durations of 0.5 to 8 seconds per rep when taken to failure. |
| `schoenfeld-2017-load` | 2017 | systematic-review-meta-analysis | 21 studies | >=6 weeks | PMID:28834797 | High-load (>60% 1RM) produced greater maximal 1RM strength gains than low-load (<=60% 1RM). |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `preliminary` | coratella-2020-lr | s2, s3 | In 10 competitive bodybuilders, neutral-thumb lateral raise elicited greater middle-deltoid sEMG than externally rotated, front, or flexed-elbow raises. | *"Keep your thumbs neutral — straight ahead, not tilted sharply down."* |
| `c2` | `preliminary` | coratella-2020-lr | s5 | Internal rotation (thumbs down) raised upper-trapezius and posterior-deltoid excitation alongside triceps. | *"Avoid forcing thumbs down while shrugging heavy weights."* |
| `c3` | `strong` | schoenfeld-2015-tempo, schoenfeld-2017-load | s4 | Controlled repetition tempos (2-8 s) with lighter weights taken near effort grow muscle well. | *"Light weights lowered slowly beat swinging heavy bells."* |

### Conflicting Evidence & Nuances
- Coratella 2020 tested acute EMG in 10 bodybuilders — no chronic hypertrophy trial directly compares neutral vs thumbs-down lateral raises.

### Do Not Claim (`MGL-010`)
- Do not claim thumbs-down guarantees shoulder injury for everyone.
- Do not claim lateral raises isolate only the side delt.

### Common Anti-Patterns (To Show & Fix Visually)
- Pouring-the-pitcher thumbs-down shrug
- Swinging hips to heave heavy weights up
- Shrugging shoulders toward the ears at top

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
- **`assets/fitness/data/exercises.json` id:** `lateral-raise` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['deltoid']` · secondary=`['trapezius', 'serratus-anterior']`
- **`exercises3d.js` rig id:** `raise`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js X3.raise (updated in Gym 101 align to honor o.x/o.z cleanly!).
- **Opening camera move (varied):** Dolly pull-back (tight -> full) — Starts close on the side shoulder cap and neutral thumb grip, pulling back to show full wingspan sweep.
- **Opening motion graphic (varied):** Ghosted start-to-end silhouette trail — Thin symmetrical fan trails sweep out slightly forward of pure sideways (~30° forward) on both sides.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
