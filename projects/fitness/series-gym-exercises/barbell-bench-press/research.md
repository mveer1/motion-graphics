# Research Dossier — Barbell Bench Press (`barbell-bench-press`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Chest** · Target: **`46 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How do elbow angle, shoulder-blade setup, and a slight J-curve bar path shape chest loading and shoulder comfort during the barbell bench press?
- **Problem:** Most beginners flare elbows out at 90 degrees and press straight up over the neck, leaking force and irritating the front of the shoulders.
- **Core thesis:** Tucking your upper arms roughly 45 degrees while pulling your shoulder blades back creates a stacked forearm line and a smooth J-curve bar path to your lower chest.
- **Mental model:** A spring-loaded J-track: shoulder blades act as the bolted base on the bench while forearms stay vertical pistons under the bar.
- **Key takeaway:** Shoulder blades back, elbows slightly tucked, press back toward your shoulders.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `stastny-2017-bp` | 2017 | systematic-review | 14 studies | Acute | PMID:28170449 | Chest (pectoralis major) and triceps brachii showed similar, dominant EMG activity over the front shoulder during flat barbell bench press. |
| `gomo-2016-bp-grip` | 2016 | acute-mechanistic | 12 men | Acute 1RM | PMID:26055260 | All three grip widths (narrow, medium, wide) produced a sticking region, but at different joint angles. |
| `kompf-2017-stick` | 2017 | narrative-review | Synthesis | Acute | PMID:27600146 | Identifies sticking points as mechanical bottlenecks where bar speed drops and form breakdown risk rises across bench, squat, and deadlift. |
| `schoenfeld-2017-load` | 2017 | systematic-review-meta-analysis | 21 studies | >=6 weeks | PMID:28834797 | High-load (>60% 1RM) produced greater maximal 1RM strength gains than low-load (<=60% 1RM). |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | stastny-2017-bp | s2 | In flat barbell bench press, the chest and triceps show dominant and similar surface EMG demand compared with the front shoulder. | *"Your chest and the back of your arms share the main push here."* |
| `c2` | `moderate` | gomo-2016-bp-grip, kompf-2017-stick | s3, s4 | Grip width alters elbow moment arms and shifts where the lift feels hardest (the sticking point), without removing the bottleneck. | *"Your grip and forearm line decide where the bar feels heaviest."* |
| `c3` | `strong` | schoenfeld-2017-load | s6 | Strength builds best with heavier loads while muscle growth works across moderate-to-heavy ranges taken close to effort. | *"Use a controlled load you can press smoothly through the full path."* |

### Conflicting Evidence & Nuances
- EMG reviews note grip width shifts triceps vs chest balance, but optimal width depends on individual shoulder mobility and arm length.
- Most bench biomechanics studies measure acute EMG or 1RM sticking points rather than long-term hypertrophy across elbow angles.

### Do Not Claim (`MGL-010`)
- Do not claim one exact grip angle is universally injury-proof.
- Do not quote muscle-activation percentages.
- Do not claim barbell bench press isolates the chest.

### Common Anti-Patterns (To Show & Fix Visually)
- Flaring elbows directly sideways at 90 degrees over the collarbone
- Bouncing the bar off the chest
- Lifting the shoulder blades off the bench at lockout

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
- **`assets/fitness/data/exercises.json` id:** `barbell-bench-press` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['pectoralis-major', 'triceps-brachii']` · secondary=`['deltoid']`
- **`exercises3d.js` rig id:** `barbell-bench-press`
- **Readiness status:** **`ready-with-bug`**
- **Engineering note:** KNOWN UPSTREAM BUG: exercises3d.js barbell-bench-press lockout reach offset is 0.3 units beyond arm reach (flagged in series-gym-101/series-learning.md chest G3). Fix before final render!
- **Opening camera move (varied):** Top-down dive tilt -> 3/4 — Starts overhead showing grip width and elbow angle, dives and tilts into crisp 3/4 side view.
- **Opening motion graphic (varied):** Bar / load-path stroke draw (J-curve) — Thin crimson J-curve traces bar path from over shoulders down to lower chest and back up.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
