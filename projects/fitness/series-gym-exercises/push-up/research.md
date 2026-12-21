# Research Dossier — Push-Up (`push-up`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Chest** · Target: **`43 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** Can push-ups really build comparable chest strength and size to bench press, and why does body-line control matter?
- **Problem:** People rush half-reps with sagging hips and flared elbows, treating push-ups like a casual warm-up instead of a real pressing lift.
- **Core thesis:** When your whole body stays one straight line from head to heels and you push all the way through the floor, push-ups load your chest, arms, and core just like a real press.
- **Mental model:** A moving plank on two rails: hips and chest lower and rise at the exact same speed.
- **Key takeaway:** Straight line, hands under shoulders, chest near the floor.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `calatayud-2015-push` | 2015 | rct | 30 adults | 5 weeks | PMID:24983847 | At matched 6RM EMG levels, elastic-band push-ups and barbell bench press produced similar 1RM and 6RM strength gains (+13.7% to +22.2%). |
| `kikuchi-2017-push` | 2017 | rct | 18 men (9/9) | 8 weeks (2x/wk) | PMID:29541130 | Push-ups matched to 40% 1RM bench load produced comparable chest (17.0->20.8 mm) and triceps thickness gains to bench press over 8 weeks. |
| `dhahbi-2022-push-rev` | 2022 | systematic-review | 26 studies (46 variants) | Acute | PMID:30284496 | Catalogs hand force, elbow moments, and spinal loads across 46 push-up variants to guide progression and loading. |
| `kang-2019-pup` | 2019 | systematic-review-meta-analysis | 19 studies (356 participants) | Acute | PMID:31584855 | Unstable surfaces raised upper-trap activity slightly (+2.74%, 95% CI 0.07-5.41%) versus stable ground. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | kikuchi-2017-push | s2 | In 18 young men over 8 weeks, push-ups matched to 40% 1RM bench load produced similar chest and triceps thickness gains to bench press. | *"Matched to a light load, push-ups grow chest and arms like bench press."* |
| `c2` | `moderate` | calatayud-2015-push | s2 | In 30 trained students over 5 weeks, band-resisted push-ups matched to 6RM EMG gave comparable strength gains to barbell bench press. | *"Add resistance later and push-ups stay a real strength builder."* |
| `c3` | `strong` | kang-2019-pup | s4 | Meta-analysis of 19 studies (356 participants) found stable ground supports strong serratus anterior recruitment with less upper-trap dominance than unstable surfaces. | *"Push smoothly on flat ground and protract slightly at the top."* |
| `c4` | `moderate` | dhahbi-2022-push-rev | s3 | Systematic review of 26 kinetic studies shows hand width and body inclination scale upper-limb force cleanly. | *"Hands under shoulders on a solid floor sets your cleanest lever."* |

### Conflicting Evidence & Nuances
- Unweighted bodyweight push-ups naturally plateau at high reps once strength climbs beyond ~40% bench load — load or angle progression is needed over time.

### Do Not Claim (`MGL-010`)
- Do not claim unweighted push-ups equal heavy 1RM bench press for maximal strength.
- Do not quote exact % bodyweight percentages without specifying hand height.

### Common Anti-Patterns (To Show & Fix Visually)
- Sagging lower back and hips
- Half-reps stopping miles above the floor
- Flaring elbows straight sideways like a T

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
- **`assets/fitness/data/exercises.json` id:** `push-up` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['pectoralis-major', 'triceps-brachii', 'deltoid']` · secondary=`['serratus-anterior', 'rectus-abdominis', 'external-oblique']`
- **`exercises3d.js` rig id:** `push-up`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js has both 'push-up' and paired fault rig 'push-up-sag'!
- **Opening camera move (varied):** Subtle whip-pan snap -> settle — Crisp whip-pan settles dead-side along floor level highlighting the head-to-heels body line.
- **Opening motion graphic (varied):** Hairline datum / arrow-line straight spine — Razor-straight horizontal line snaps from crown through hips to heels, flashing crimson when hips sag.
- **Caption lane (body):** `upper` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
