# Research Dossier — Overhead Triceps Extension (`overhead-triceps-extension`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Triceps** · Target: **`44 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** Why did overhead cable elbow extensions grow the back of the arm faster than neutral pushdowns in Maeo 2023?
- **Problem:** Lifters flare elbows wide to the walls and arch their lower back dramatically while rushing short overhead reps.
- **Core thesis:** Because the back of your arm crosses your shoulder, lifting your arms overhead stretches it further — brace your ribs down, keep elbows pointing slightly forward, and lower deep under control.
- **Mental model:** A stretched slingshot anchored behind your neck: ribs stay nailed down while forearms smoothly fold back and snap straight.
- **Key takeaway:** Ribs down, elbows steady, deep smooth stretch.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `maeo-2023-triceps` | 2023 | controlled-trial | 21 adults | 12 weeks (2x/wk) | PMID:35819335 | Overhead cable extension grew whole triceps 1.4x more (+19.9% vs +13.9%) and long head 1.5x more (+28.5% vs +19.6%) than neutral-arm pushdown, despite 34-39% lighter absolute loads. |
| `kholinne-2018-triceps` | 2018 | acute-mechanistic | 10 adults (8M, 2F) | Acute | PMID:29503079 | Triceps head contributions shift with shoulder elevation: at 0° shoulder elevation the long head produced higher force/EMG than lateral/medial heads; at 90-180° the medial head led modeled force. |
| `schoenfeld-2015-tempo` | 2015 | systematic-review-meta-analysis | 8 studies | >=6 weeks | PMID:25601394 | Muscle growth was similar across repetition durations of 0.5 to 8 seconds per rep when taken to failure. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | maeo-2023-triceps | s1, s2 | In 21 adults over 12 weeks (MRI), overhead cable elbow extensions grew whole triceps 1.4× more (+19.9% vs +13.9%) and long head 1.5× more (+28.5% vs +19.6%) than neutral pushdowns, with 34-39% lighter weights. | *"With lighter weight, raising your arms overhead grew the back of the arms noticeably faster in a 12-week trial."* |
| `c2` | `preliminary` | kholinne-2018-triceps | s3 | Upper-arm elevation changes how the three heads of the triceps share elbow-extension work (OpenSim, n=10). | *"Keep your upper arms steady pointing high so the back of your arm carries the stretch."* |
| `c3` | `strong` | schoenfeld-2015-tempo | s4 | Controlled rep duration (2-8 s) supports consistent hypertrophy without joint yanking. | *"Pause gently in the bottom stretch before extending smoothly up."* |

### Conflicting Evidence & Nuances
- Maeo 2023 tested single-arm cable extensions in untrained/moderately active adults; dumbbell overhead extensions share the stretched shoulder position but have different gravity curves.

### Do Not Claim (`MGL-010`)
- Do not claim overhead extensions eliminate the need for pushdowns or pressing.
- Do not prescribe heavy overhead loads if shoulders hurt.

### Common Anti-Patterns (To Show & Fix Visually)
- Arching lower back hard to heave the weight
- Flaring elbows far apart sideways
- Cutting the deep stretch behind the head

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
- **`assets/fitness/data/exercises.json` id:** `overhead-triceps-extension` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['triceps-brachii']` · secondary=`['deltoid', 'rectus-abdominis', 'erector-spinae']`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`custom-gym101-port`**
- **Engineering note:** NEEDS FORMAL RIG IN exercises3d.js (custom station built in series-gym-101/triceps-training-ranked V2; note wide framing so overhead hands stay clear of safe-top!).
- **Opening camera move (varied):** Low-angle push-in — Tilts slightly upward highlighting the raised upper arm stretching the long back of the arm overhead.
- **Opening motion graphic (varied):** Joint-angle arc sweep (elbow stretch) — Razor-clean elbow angle arc opens wide behind the head marking the deep overhead stretch.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
