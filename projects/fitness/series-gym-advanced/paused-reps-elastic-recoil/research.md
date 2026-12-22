# Research Synthesis — GA-16: What Two Silent Seconds at the Bottom of a Lift Really Do

> **Status:** Draft verified via Europe PMC REST API (`resultType=core` + fullTextXML for PMC conference abstracts), 2026-12-22 (0 retractions).  
> **Series:** `fitness / gym-advanced` (`short`, target `54 s`, portrait `720×1280 @ 30 fps`).  
> **Research question:** How fast does stretch-shortening rebound decay during a pause, and how much load difference exists between touch-and-go and concentric-only pressing?

## 1. Core Question & Scope
Wilson et al. 1991 (n=12, 95% max bench) modeled prior-stretch augmentation decaying exponentially with pause length (half-life = 0.85 s, p<0.01); elastic stiffness inversely tracked benefit (r=-0.718). García-Ramos 2021 (n=113) measured touch-and-go bench 1RM 7.80% (M) / 7.62% (F) above concentric-only. Komi 2000 & Kubo 1999 explain stored tendon energy + stretch reflex.

- **Form / complexity budget (`MGL-009`):** `short` — 1 mechanism (exponential decay of elastic rebound during a pause), 3 terms (rebound, half-life, dead-stop strength).
- **Medical boundary:** General education, not medical advice. Select manageable paused loads and use spotters or safety pins.

## 2. Verified Sources (Europe PMC, 2026-12-22)
| Source ID | Citation | Design | Sample (`n`) / Duration | Key Finding (Verbatim Scope) | Status |
|---|---|---|---|---|---|
| `wilson-1991-half-life` | Wilson GJ, Elliott BC, Wood GA. The effect on performance of imposing a delay during a stretch-shorten cycle movement. Med Sci Sports Exerc 1991;23(3):364-370. (PMID:2020276) | controlled-trial | n=12 · 95% max bench press | Prior-stretch boost decayed as a negative exponential with pause duration, half-life = 0.85 s (p<0.01). | Peer-reviewed |
| `wilson-1991-sec` | Wilson GJ, Wood GA, Elliott BC. Optimal stiffness of series elastic component in a stretch-shorten cycle activity. J Appl Physiol (1985) 1991;70(2):825-833. (PMID:2022574) | controlled-trial | n=12 · Rebound vs concentric-only bench | Elastic stiffness inversely correlated with stretch benefit (r=-0.718, p<0.01). | Peer-reviewed |
| `komi-2000-ssc` | Komi PV. Stretch-shortening cycle: a powerful model to study normal and fatigued muscle. J Biomech 2000;33(10):1197-1206. (PMID:10899328) | narrative-review | Review · Biomechanics review | Stretch-shortening cycle combines stored elastic energy with short-latency stretch reflex to boost upward force. | Peer-reviewed |
| `kubo-1999-tendon` | Kubo K, Kawakami Y, Fukunaga T. Influence of elastic properties of tendon structures on jump performance in humans. J Appl Physiol (1985) 1999;87(6):2090-2096. (PMID:10601154) | controlled-trial | n=31 · Tendon ultrasound + jumps | Tendon/aponeurosis compliance underpins elastic energy storage and recoil in countermovement actions. | Peer-reviewed |
| `garcia-ramos-2021-bench` | García-Ramos A, Janicijevic D, Jukic I. Concentric-Only Versus Touch-and-Go Bench Press One-Repetition Maximum in Men and Women. Sports Health 2021;13(4):373-379. (PMID:33541232) | rct | n=113 · Touch-and-go vs concentric-only bench | Touch-and-go bench 1RM exceeded concentric-only by 7.80% (men) and 7.62% (women) direct (8.29% / 7.49% RTF). | Peer-reviewed |
| `martinez-cava-2019-rom` | Martínez-Cava A, Morán-Navarro R, Hernández-Belmonte A, Courel-Ibáñez J, Conesa-Ros E, González-Badillo JJ, Pallarés JG. Range of Motion and Sticking Region Effects on the Bench Press Load-Velocity Relationship. J Sports Sci Med 2019;18(4):645-652. (PMID:31827348) | controlled-trial | n=42 · Bench ROM & load-velocity | Range of motion and sticking region shift load-velocity profiles and maximal bench performance. | Peer-reviewed |

## 3. Evidence-Graded Claims
| Claim | Statement | Grade | Sources | Safe Film Wording |
|---|---|---|---|---|
| `c1` | Prior-stretch boost in heavy bench press decayed exponentially with pause time (half-life 0.85 s, p<0.01; Wilson 1991, n=12), inversely linked to series elastic stiffness (r=-0.718). | `moderate` | wilson-1991-half-life, wilson-1991-sec, komi-2000-ssc, kubo-1999-tendon | Wilson nineteen ninety-one measured bounce fading by half every zero-point-eight-five seconds on heavy bench — leaving mostly raw muscle power by two seconds. |
| `c2` | Touch-and-go bench 1RM exceeded concentric-only by 7.80% (men) and 7.62% (women) in n=113 adults (García-Ramos 2021), and ROM shifts velocity profiles (Martínez-Cava 2019). | `moderate` | garcia-ramos-2021-bench, martinez-cava-2019-rom | In one hundred thirteen lifters, bounce added about eight percent on bench — not fifteen — so lower the weight slightly for clean pauses. |

## 4. Conflicting Evidence & Nuances
- Gym lore cites '15% weaker paused reps', whereas García-Ramos 2021 (n=113) found ~7.6-7.8% direct bench difference vs concentric-only.

## 5. Do Not Claim
- Do NOT claim Wilson's 0.85 s bench half-life is an exact universal constant for squats, calves, or every tendon.
- Do NOT claim paused reps drop 1RM by a fixed 15% or guarantee zero injuries.

## 6. Sample, Method & Evidence-Gap Caveats
- Any remaining-recoil number shown at 2.0 s (~19.6%) is derived from Wilson's 0.85 s bench exponential model — label explicitly as model-based!
- Wilson 1991 tested 12 experienced men at 95% max bench.

## 7. Plain-First Language Translation (`MGL-013`)
| Technical / Jargon Term | Plain Everyday First Words |
|---|---|
| Stretch-shortening cycle (SSC) | quick bounce using tendon spring |
| Exponential half-life | time for bounce to drop by half |
| Concentric-only / dead stop | lifting from zero momentum |

## 8. 3D Scene, Camera, Motion-Graphic & Gym Prop Notes
- **3D rigs verified (`fitness.rig3d_exercises()` / `rig3d-check.js`):** `barbell-bench-press, squat, calfraise`
- **Custom SVG / asset gaps flagged:** GAP: No 3D spring mesh -> custom hairline tendon-spring SVG fading over 0 -> 2.0 s beside live 3D rep!
- **Restrained light gym props (`#E5EBF2` / `#CDD6E2`):** flat bench, matte rack uprights
- **Opening camera move:** Split-frame vertical drop (bounce vs 2 s hold)
- **Opening motion graphic:** Exponential spring-coil decay curve (t½ = 0.85 s, Wilson 1991)
- **Motion-graphic devices:** Exponential spring-coil decay SVG (t½=0.85 s), Split bounce vs 2 s hold, 7.8% vs 15% myth bar
- **Visual design notes:** Show spring SVG coils uncoiling teal -> pale slate over 0 -> 2 s with crisp 0.85 s half-life tick.
