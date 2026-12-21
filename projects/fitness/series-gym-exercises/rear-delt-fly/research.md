# Research Dossier — Rear Delt Fly (`rear-delt-fly`)

> Series: `projects/fitness/series-gym-exercises/` · Group: **Shoulders** · Target: **`46 s` portrait `720×1280 @ 30 fps`**  
> Verified date: `2026-12-21` (all citations read from Europe PMC REST API `resultType=core` abstracts — zero fabricated studies or activation percentages).  
> Gold-standard template: `projects/fitness/series-gym-exercises/romanian-deadlift/`.

## 1. Research Question & Core Thesis
- **Question:** How do hand grip, arm path, and avoiding a shoulder-blade yank target the back of the shoulders during a rear delt fly?
- **Problem:** Lifters squeeze heavy dumbbells up like a row, letting upper-back muscles and momentum take over from the back of the shoulders.
- **Core thesis:** Support your chest on an incline pad, hold a neutral grip (palms facing each other), and sweep your arms out wide like opening wings — stopping right as your arms line up with your torso.
- **Mental model:** Push the dumbbells outward away from your spine, not upward toward the ceiling.
- **Key takeaway:** Neutral grip, sweep wide, stop at torso level.

## 2. Verified Primary Sources (Europe PMC)

| ID | Year | Design | Sample (`n`) | Duration | PMID | Key Finding |
|---|---:|---|---|---|---|---|
| `schoenfeld-2013-rdf` | 2013 | acute-mechanistic | 19 men | Acute | PMID:23302754 | Neutral-grip reverse fly machine elicited significantly greater mean posterior deltoid (p=0.046) and infraspinatus (p=0.002) EMG than pronated grip. |
| `zhu-2025-facepull` | 2025 | acute-mechanistic | 10 men | Acute | PMID:41964926 | Standing face pull (58.18 N) and bent-over dumbbell raise (58.59 N) produced comparable modeled posterior deltoid force, significantly exceeding bent-over dumbbell row (47.91 N, p<0.001). |
| `reinold-2004-cuff` | 2004 | acute-mechanistic | 10 adults | Acute | PMID:15296366 | Sidelying external rotation maximized infraspinatus/teres minor activity; prone horizontal abduction at 100° with full external rotation elicited peak posterior and middle deltoid activity. |

## 3. Evidence-Graded Claims & Safe Spoken Wording

| Claim | Grade | Sources | Scenes | Technical Statement | Safe Plain-Spoken Wording (`MGL-013`) |
|---|---|---|---|---|---|
| `c1` | `moderate` | schoenfeld-2013-rdf | s2, s3 | In 19 trained men on the reverse-fly machine, neutral grip elicited higher posterior deltoid (p=0.046) and infraspinatus (p=0.002) EMG than pronated grip. | *"Turning your palms to face each other hits the back of your shoulders more cleanly."* |
| `c2` | `preliminary` | zhu-2025-facepull | s2 | OpenSim modeling (n=10 men) found bent-over rear-delt raises matched face pulls and exceeded bent-over rows for estimated posterior deltoid force. | *"Wide-arc sweeps load the back of the shoulder far more than standard rows."* |
| `c3` | `preliminary` | reinold-2004-cuff | s4 | Horizontal abduction with controlled arm rotation also engages deeper shoulder stabilizers. | *"Control every lower back down under tension."* |

### Conflicting Evidence & Nuances
- Schoenfeld 2013 tested a reverse-fly machine rather than free dumbbells — exact arm comfort still varies slightly per person.

### Do Not Claim (`MGL-010`)
- Do not claim rear delt flyes completely turn off the mid-back muscles.
- Do not quote exact %MVIC differences as growth percentages.

### Common Anti-Patterns (To Show & Fix Visually)
- Pinching elbows sharply inward into a row
- Jerking torso off the chest pad
- Using heavy momentum swinging dumbbells high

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
- **`assets/fitness/data/exercises.json` id:** `rear-delt-fly` (present: `yes`)
- **Recorded muscles (`exercises.json`):** primary=`['deltoid', 'rhomboids', 'trapezius']` · secondary=`['infraspinatus', 'erector-spinae']`
- **`exercises3d.js` rig id:** `NONE`
- **Readiness status:** **`custom-gym101-port`**
- **Engineering note:** NEEDS FORMAL RIG IN exercises3d.js (chest-supported rear-delt fly was custom-built in series-gym-101/shoulder-training-guide V2, pad fixed at len=225, y=342, z=118!).
- **Opening camera move (varied):** Fast 3/4 orbit settle — Orbits from high side view into crisp elevated rear-3/4 showing upper-back sweep and chest pad.
- **Opening motion graphic (varied):** Kinetic split-mask title reveal — Clean thin title wipes up as subtle dotted sweep trails expand outward from Tibi's shoulder blades.
- **Caption lane (body):** `lower` (`lower` default; `upper` when floor/low gear crowds the lower third).

## 6. Medical Boundary & Research Requests
- **Medical boundary:** General education about exercise physiology and lifting technique, not individual medical advice. See a qualified professional for pain, injury, or health conditions.
- **Open research requests:** None blocking Phase 2. Before public release, human reviewer must complete G1 accuracy sign-off (`qa/fitness-signoff.json`).
