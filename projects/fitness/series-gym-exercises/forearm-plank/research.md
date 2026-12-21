# Research Dossier — Forearm Plank (`forearm-plank`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Core** · Target: **`44 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** Why does a 20-second tucked-hip plank beat a lazy 3-minute sagging plank?
- **Problem:** People proudly chase multi-minute plank timers while sagging their lower back or hiking their hips up in a pyramid.
- **Core thesis:** Tuck your hips gently under, squeeze your glutes, pull elbows subtly toward your toes without moving them, and hold razor-sharp tension for shorter, cleaner sets.
- **Mental model:** Shorten the front of your torso like sliding your ribs toward your belt buckle — turning a passive hang into an active ab brace.
- **Key takeaway:** Tuck hips, squeeze glutes, pull elbows toward toes.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `schoenfeld-2014-plank` | 2014 | acute-mechanistic | 19 adults | Acute | PMID:25325773 | Adding a posterior pelvic tilt (tucking the hips) and a longer lever (elbows slightly forward) significantly raised upper/lower abs and oblique EMG vs a standard plank (p<0.001). |
| `snarr-2014-plank` | 2014 | acute-mechanistic | 12 adults | Acute | PMID:25264667 | Instability tools increased superficial ab EMG during planks, but also raised lower-back erector spinae activity — warranting caution for sensitive backs. |
| `oliva-2020-core-rev` | 2020 | systematic-review | PRISMA review (2012-2020) | Acute | PMID:32560185 | Free-weight exercises produced the highest rectus abdominis, external oblique, and erector spinae EMG; core stability drills led internal oblique activity. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | schoenfeld-2014-plank | s1, s3 | In 19 adults doing 30 s holds, adding posterior pelvic tilt (hip tuck) and a slightly longer lever (elbows forward) significantly increased upper abs, lower abs, and oblique EMG (p<0.001). | *"Tucking your hips gently under and pulling tight wakes up your abs way harder than just hanging out."* |
| `c2` | `preliminary` | snarr-2014-plank | s4 | In 12 adults, unstable plank surfaces raised superficial ab EMG along with lower-back erector spinae activity. | *"Master a rock-solid floor plank before adding wobble gear."* |
| `c3` | `moderate` | oliva-2020-core-rev | s2 | Systematic review notes free-weight lifts also strongly challenge the core alongside targeted stability holds. | *"A crisp active brace transfers straight into squats, rows, and presses."* |

### Conflicting Evidence & Nuances
- Long-lever planks increase shoulder demand — beginners should nail the neutral tucked-hip plank with elbows directly under shoulders first.

### Do Not Claim (`MGL-010`)
- Do not claim planks flatten belly fat (spot reduction myth).
- Do not advise holding breath rigidly until dizzy.

### Common Anti-Patterns (To Show & Fix Visually)
- Sagging hips hanging on the lower back
- Piking hips high up into a tent
- Chasing 3-minute sloppy holds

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
- **`assets/fitness/data/exercises.json` id:** `plank` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['rectus-abdominis', 'external-oblique']` · secondary=`[]`
- **`exercises3d.js` rig id:** `plank`
- **Readiness status:** **`ready`**
- **Engineering note:** READY: exercises3d.js X3.plank!
- **Opening camera move (varied):** Subtle whip-pan snap -> settle — Snaps cleanly down to low floor side profile showing the straight head-to-heel line.
- **Opening motion graphic (varied):** Bar / load-path stroke draw (pelvic-tilt tuck arrow) — Crisp hairline arrow tucks tailbone subtly under while straight datum locks from shoulders through hips to heels.
- **Caption lane (body):** `upper` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
