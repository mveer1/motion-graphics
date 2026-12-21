# Research Dossier — Incline Dumbbell Curl (`incline-dumbbell-curl`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Biceps** · Target: **`45 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How does letting the arms hang behind the torso on an incline bench shift elbow-flexor growth?
- **Problem:** Lifters scoop their elbows straight forward as they curl, instantly turning the incline curl back into an ordinary standing curl.
- **Core thesis:** Keep your head and back relaxed on the bench and let your upper arms hang straight behind your torso — curling upward without letting your elbows drift forward.
- **Mental model:** A stretched rubber band pinned behind your torso: keep the shoulder still so the front of your upper arm does the whole curl from stretch to squeeze.
- **Key takeaway:** Back flat, elbows stay behind, slow full stretch.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `kobayashi-2026-biceps` | 2026 | controlled-trial | 21 adults | 12 weeks (2x/wk) | PMID:42829982 | MRI volume: incline curl grew biceps brachii more (+22.1% vs +18.9%), while preacher grew brachialis (+21.1% vs +17.1%) and brachioradialis (+17.6% vs +13.5%) more. |
| `kassiano-2025-biceps` | 2025 | rct | 63 women (30/33) | 8 weeks (2x/wk) | PMID:39809454 | Incline curls increased proximal elbow-flexor thickness slightly more (+0.08 cm), while preacher curls increased distal thickness slightly more (+0.10 cm). Strength gains were exercise-specific. |
| `oliveira-2009-inc` | 2009 | acute-mechanistic | 22 adults | Acute | PMID:24150552 | Standing dumbbell curl and incline dumbbell curl maintained biceps long-head EMG across the full range, whereas preacher curl peaked early and dropped off at the top. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | kobayashi-2026-biceps | s2 | In 21 untrained adults over 12 weeks (MRI), incline curls grew biceps brachii more (+22.1% vs +18.9%) while preacher curls grew brachialis (+21.1% vs +17.1%) and brachioradialis (+17.6% vs +13.5%); total elbow-flexor growth was similar (+17.6% vs +19.2%). | *"Having arms behind your body emphasizes the main biceps muscle slightly more — both curls grow arms great."* |
| `c2` | `moderate` | kassiano-2025-biceps | s2 | In 63 young women over 8 weeks, incline curls grew upper (proximal) thickness slightly more (+0.08 cm) while preacher grew lower (distal) slightly more (+0.10 cm). | *"That long stretch shifts feel slightly higher up your upper arm."* |
| `c3` | `moderate` | oliveira-2009-inc | s3, s4 | Incline curls maintain high biceps EMG across the entire elbow range when shoulder angle stays fixed (n=22). | *"Freeze your upper arms hanging straight down behind you."* |

### Conflicting Evidence & Nuances
- Kobayashi 2026 & Kassiano 2025 confirm total arm growth is similar between incline and preacher curls — head-specific differences are small-to-moderate, not night-and-day.

### Do Not Claim (`MGL-010`)
- Do not claim incline curls double biceps growth.
- Do not set bench flat (0°) which can overstress the front shoulder capsule.

### Common Anti-Patterns (To Show & Fix Visually)
- Swinging elbows far forward during the lift
- Lifting head/shoulders violently off the bench
- Stopping halfway down before full stretch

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
- **`assets/fitness/data/exercises.json` id:** `incline-curl` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['biceps-brachii', 'brachialis']` · secondary=`['brachioradialis', 'forearm-flexors']`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`custom-gym101-port`**
- **Engineering note:** NEEDS FORMAL RIG IN exercises3d.js (custom incline curl station referenced in series-gym-101/biceps-curls-rated; bench ~45–60°).
- **Opening camera move (varied):** Fast 3/4 orbit settle — Orbits briskly into clean side view exposing the shoulder drifting behind the torso on the incline bench.
- **Opening motion graphic (varied):** Line-of-pull / gravity plumb line — Vertical plumb line drops from shoulder joint down behind the back, highlighting the stretched upper-arm angle.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
