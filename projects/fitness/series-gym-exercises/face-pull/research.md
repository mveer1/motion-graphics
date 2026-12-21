# Research Dossier — Face Pull (`face-pull`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Back** · Target: **`46 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** Why does turning the thumbs back at the end of a face pull matter for rear shoulders and upper-back balance?
- **Problem:** Most lifters turn face pulls into a heavy horizontal row pulling elbows back with knuckles forward, skipping the external rotation that balances the shoulder.
- **Core thesis:** Pull the rope apart toward your forehead and lead with your thumbs pointing behind you so your hands beat your elbows back.
- **Mental model:** Hands finish first like a double-biceps pose: rope splits past your ears while thumbs point straight behind you.
- **Key takeaway:** Light weight, pull apart, thumbs finish behind your ears.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `zhu-2025-facepull` | 2025 | acute-mechanistic | 10 men | Acute | PMID:41964926 | Standing face pull (58.18 N) and bent-over dumbbell raise (58.59 N) produced comparable modeled posterior deltoid force, significantly exceeding bent-over dumbbell row (47.91 N, p<0.001). |
| `reinold-2004-cuff` | 2004 | acute-mechanistic | 10 adults | Acute | PMID:15296366 | Sidelying external rotation maximized infraspinatus/teres minor activity; prone horizontal abduction at 100° with full external rotation elicited peak posterior and middle deltoid activity. |
| `cools-2007-scap` | 2007 | acute-mechanistic | 45 adults | Acute | PMID:17606671 | Identified exercises including external rotation and horizontal abduction with external rotation as favoring middle/lower trapezius over upper trapezius. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `preliminary` | zhu-2025-facepull | s2 | In 10 men modeled in OpenSim, standing face pull (58.2 N) matched bent-over dumbbell raise (58.6 N) for estimated posterior deltoid force, beating bent-over row (47.9 N, p<0.001). | *"Face pulls load the back of your shoulders hard — comparable to rear-delt raises."* |
| `c2` | `preliminary` | reinold-2004-cuff | s3, s4 | Adding external rotation at high shoulder angles strongly recruits the posterior deltoid and rotator-cuff external rotators (intramuscular EMG, n=10). | *"Rotating your thumbs back wakes up the deep shoulder stabilizers."* |
| `c3` | `moderate` | cools-2007-scap | s3 | Horizontal abduction with external rotation scored favorably for recruiting middle and lower trapezius with low upper-trap dominance (n=45). | *"Keep your shoulders relaxed down while squeezing shoulder blades together."* |

### Conflicting Evidence & Nuances
- Face pull has very few direct hypertrophy RCTs; Zhu 2025 uses musculoskeletal modeling (n=10) and Reinold/Cools use rehab EMG protocols.

### Do Not Claim (`MGL-010`)
- Do not claim face pulls cure shoulder pain or rotator-cuff tears.
- Do not use heavy ego loads.

### Common Anti-Patterns (To Show & Fix Visually)
- Leaning back to heave heavy stacks
- Letting elbows beat hands back (internal rotation finish)
- Shrugging shoulders toward ears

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
- **`assets/fitness/data/exercises.json` id:** `face-pull` (present: `NO — needs entry`)
- **Recorded muscles (`exercises.json`):** primary=`TBD` · secondary=`TBD`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`needs-new`**
- **Engineering note:** NEEDS NEW 3D RIG: standing cable pulley at face/forehead height with rope attachment (missing from exercises.json & exercises3d.js).
- **Opening camera move (varied):** Top-down dive tilt -> 3/4 — Angles downward past the upper back, settling at crisp side-3/4 showing elbows and thumbs pulling back.
- **Opening motion graphic (varied):** Line-of-pull / gravity plumb line — Horizontal hairline vector runs from high pulley toward forehead while forearms rotate upright into a double-check shape.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
