# Research Dossier — Seated Cable Row (`seated-cable-row`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Back** · Target: **`42 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How do quiet torso posture, shoulder-blade glide, and kept-down shoulders shape seated cable row effectiveness?
- **Problem:** Lifters rock far forward and throw themselves backward on every rep while shrugging shoulders up toward their ears.
- **Core thesis:** Sit tall with knees softly bent, let your shoulder blades glide forward gently in the stretch, then drive elbows past your torso while keeping your shoulders down and back quiet.
- **Mental model:** A sliding drawer: the handle travels on a flat track while your torso stays planted upright like the cabinet frame.
- **Key takeaway:** Sit tall, shoulders down, row smooth to your belly.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `padovan-2025-srow` | 2025 | acute-mechanistic | 14 men | Acute HD-sEMG | PMID:41562724 | Fixed vs free shoulder-blade seated rows yielded comparable overall muscle excitation, with slight edges for fixed scapulae in posterior delt (concentric) and mid-trap/lats (eccentric). |
| `fujita-2020-srow` | 2020 | acute-mechanistic | 20 adults | Acute to failure | PMID:32448047 | Back-focus verbal cues increased lat EMG (+15.2%, p=0.030) on early reps of seated row, but differences disappeared under fatigue on final reps. |
| `cronin-2007-srow` | 2007 | acute-mechanistic | 8 rowers | Acute | PMID:18076253 | In seated cable rows, peak force occurred within the first 25% of movement time (~8.3% of pull distance), highlighting controlled pull initiation rather than yanking back. |
| `dosanjos-2024-srow` | 2024 | controlled-trial | 8 men | Acute | PMID:39177899 | EMG biofeedback lowered excessive upper-trapezius activity by ~10% during wide-grip seated rows, supporting cueing shoulders down away from the ears. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `preliminary` | padovan-2025-srow | s3 | In 14 trained men (HD-sEMG), fixed and free shoulder-blade seated rows yielded comparable overall excitation with subtle upper-back shifts. | *"Let your shoulders glide smoothly forward and squeeze back together."* |
| `c2` | `preliminary` | fujita-2020-srow | s3 | In 20 beginners, back-focus verbal cues boosted lat EMG (+15.2%, p=0.030) on early reps before fatigue leveled the signal. | *"Think elbows sliding back past your sides, not yanking with wrists."* |
| `c3` | `preliminary` | dosanjos-2024-srow | s2, s4 | EMG biofeedback cut unwanted upper-trap tension by ~10% in wide seated rows (n=8 men). | *"Keep your shoulders dropped low away from your ears."* |
| `c4` | `preliminary` | cronin-2007-srow | s3 | Peak rowing force arrives in the first quarter of the pull, rewarding a smooth, controlled start. | *"Start the pull smooth — no jerky yank off the stack."* |

### Conflicting Evidence & Nuances
- Padovan 2025 notes fixing shoulder blades changes spatial distribution slightly on eccentric phase; free controlled glide is intuitive for most beginners.

### Do Not Claim (`MGL-010`)
- Do not claim one handle (V-bar vs wide bar) completely isolates lats vs mid-back.
- Do not quote exact EMG % reductions as guaranteed hypertrophy differences.

### Common Anti-Patterns (To Show & Fix Visually)
- Throwing torso backward past vertical ('seated-cable-row-rock')
- Shrugging shoulders into neck
- Rounding lower back forward to chase extra stack travel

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
- **`assets/fitness/data/exercises.json` id:** `seated-cable-row` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['latissimus-dorsi', 'rhomboids', 'trapezius']` · secondary=`['deltoid', 'teres-major', 'biceps-brachii', 'brachialis']`
- **`exercises3d.js` rig id:** `seated-cable-row`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js has both 'seated-cable-row' and paired fault rig 'seated-cable-row-rock'!
- **Opening camera move (varied):** Lateral track along load path — Glides smoothly along the horizontal cable line from pulley stack into Tibi's midsection.
- **Opening motion graphic (varied):** Bar / load-path stroke draw (horizontal cable arrow) — Sharp crimson dashed line tracks straight horizontal pull vector while torso stays pinned upright.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
