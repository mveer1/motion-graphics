# Research Dossier — Hammer Curl (`hammer-curl`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Biceps** · Target: **`40 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** What does a neutral thumbs-up grip actually do on hammer curls compared with palms-up curls?
- **Problem:** Lifters swing giant weights across their chest claiming hammer curls magically 'isolate' one tiny muscle.
- **Core thesis:** A neutral grip puts your forearm in a strong, joint-friendly thumbs-up line where your upper arm and outer forearm team up evenly — curled cleanly straight up beside your ribs.
- **Mental model:** Hammering a nail straight down: thumbs lead straight up on train tracks alongside your torso.
- **Key takeaway:** Thumbs up, elbows quiet, curl straight up and down.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `boland-2008-brach` | 2008 | acute-mechanistic | 10 adults | Acute | PMID:19084189 | Brachioradialis fired strongly during elbow flexion regardless of neutral, pronated, or supinated forearm grip — acting as a steady elbow stabilizer, with higher concentric (23%) than eccentric (11%) MVIC activity. |
| `coratella-2023-grip` | 2023 | acute-mechanistic | 10 men | Acute | PMID:36976950 | Supinated grip produced higher concentric biceps excitation (+19% vs pronated, +12% vs neutral) and slightly more brachioradialis excitation than pronated/neutral. |
| `chen-2025-forearm` | 2025 | observational | 36 men | Acute | PMID:40604986 | Forearm rotation and elbow angle interacted: biceps activity favored supinated grip across 30-90°, while brachioradialis showed higher activity with pronation at flexed angles (90-120°). |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `preliminary` | boland-2008-brach | s1, s2 | Fine-wire EMG (n=10) showed brachioradialis fires consistently during elbow flexion across neutral, pronated, and supinated grips — acting as a reliable stabilizer (higher concentric than eccentric). | *"Your forearm muscle works across every curl grip — hammer curls just feel great and let you hold a natural grip."* |
| `c2` | `preliminary` | coratella-2023-grip | s2 | In 10 bodybuilders, neutral grip recruited slightly less biceps EMG than supinated (-12%) while demanding more front-shoulder stability. | *"Palms-up curls hit the main biceps bump slightly more, so hammer curls pair great with them."* |
| `c3` | `preliminary` | chen-2025-forearm | s3 | Forearm rotation and elbow angle interact across loaded curls, favoring steady elbow control. | *"Keep elbows quiet beside your ribs as thumbs lead straight up."* |

### Conflicting Evidence & Nuances
- Popular gym advice claims hammer curls isolate the brachioradialis; Boland 2008 fine-wire EMG shows it contributes similarly across grip rotations.

### Do Not Claim (`MGL-010`)
- Do not claim hammer curls isolate one forearm muscle.
- Do not quote exact %MVIC numbers as growth predictions.

### Common Anti-Patterns (To Show & Fix Visually)
- Swinging dumbbells diagonally across the chest
- Using aggressive hip momentum
- Cutting out the bottom extension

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
- **`assets/fitness/data/exercises.json` id:** `hammer-curl` (present: `NO — needs entry`)
- **Recorded muscles (`exercises.json`):** primary=`TBD` · secondary=`TBD`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`needs-new`**
- **Engineering note:** NEEDS NEW 3D RIG: adapt X3.curl with neutral wrist orientation (palms facing inward; see series-gym-101/biceps-curls-rated for neutral grip pose).
- **Opening camera move (varied):** Lateral track along load path — Tracks upward along the neutral-thumb dumbbell arc from thigh past shoulder.
- **Opening motion graphic (varied):** Ghosted start-to-end silhouette trail — Crisp thumbs-up neutral trail highlights forearm and outer elbow flexor working together.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
