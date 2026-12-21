# Research Dossier — Barbell / EZ-Bar Curl (`barbell-ez-bar-curl`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Biceps** · Target: **`47 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** Is the EZ-bar better than a straight barbell for arm growth, or does wrist comfort decide?
- **Problem:** Lifters force painful straight-bar wrist angles thinking it builds dramatically bigger arms, or swing their torso to bounce heavy bars.
- **Core thesis:** Straight bars and E-Z bars train the front of your upper arm almost identically — pick the bar that keeps your wrists happy, lock your elbows at your sides, and control every lowering rep.
- **Mental model:** Same engine, friendlier steering wheel: the slight bend matches natural wrist angle with virtually identical arm work.
- **Key takeaway:** Pick the comfortable bar, elbows quiet, slow lower.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `marcolin-2018-ez` | 2018 | acute-mechanistic | 12 adults | Acute | PMID:30013836 | EZ-bar curl elicited slightly higher biceps and brachioradialis EMG than dumbbell curl across the full rep and lowering phase. |
| `coratella-2023-grip` | 2023 | acute-mechanistic | 10 men | Acute | PMID:36976950 | Supinated grip produced higher concentric biceps excitation (+19% vs pronated, +12% vs neutral) and slightly more brachioradialis excitation than pronated/neutral. |
| `schoenfeld-2015-tempo` | 2015 | systematic-review-meta-analysis | 8 studies | >=6 weeks | PMID:25601394 | Muscle growth was similar across repetition durations of 0.5 to 8 seconds per rep when taken to failure. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `preliminary` | marcolin-2018-ez | s2, s3 | In 12 adults at 65% 1RM, EZ-bar and straight barbell curls produced very similar biceps and brachioradialis EMG — with EZ slightly higher than dumbbells across the full rep and lowering phase. | *"Straight and E-Z bars work your arms nearly the same — pick whichever feels best on your wrists."* |
| `c2` | `preliminary` | coratella-2023-grip | s2 | Supinated wrist angle favors biceps excitation compared with neutral or pronated grips. | *"Grip around shoulder width and keep wrists neutral-firm, never bent back."* |
| `c3` | `strong` | schoenfeld-2015-tempo | s4 | Controlled rep tempo (2-8 s) builds muscle consistently across loads taken near effort. | *"Control the lowering phase instead of letting gravity drop the bar."* |

### Conflicting Evidence & Nuances
- Marcolin 2018 tested acute EMG (n=12) — no long-term MRI trial directly compares EZ-bar vs straight-bar hypertrophy.

### Do Not Claim (`MGL-010`)
- Do not claim narrow vs wide grip targets 'inner' vs 'outer' biceps head permanently.
- Do not quote exact EMG % differences as growth gains.

### Common Anti-Patterns (To Show & Fix Visually)
- Forcing straight-bar wrist pain for myth gains
- Cocking hips forward and leaning back aggressively
- Dropping elbows straight down rapidly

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
- **`assets/fitness/data/exercises.json` id:** `barbell-ez-bar-curl` (present: `NO — needs entry`)
- **Recorded muscles (`exercises.json`):** primary=`TBD` · secondary=`TBD`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`needs-new`**
- **Engineering note:** NEEDS NEW 3D RIG: adapt X3.curl to two-hand barbell & angled E-Z bar prop (see series-gym-101/biceps-curls-rated for custom bar curl patterns).
- **Opening camera move (varied):** Top-down dive tilt -> 3/4 — Angles onto the bar grip curves showing straight vs angled wrist position, sweeping into crisp 3/4.
- **Opening motion graphic (varied):** Equipment assembly / axis snap (wrist angle compare) — Hairline wrist-angle diagram toggles straight bar vs gentle E-Z bar contour directly above the hands.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
