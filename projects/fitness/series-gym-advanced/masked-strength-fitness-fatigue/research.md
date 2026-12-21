# Research Synthesis — GA-05: Too Tired to Show Your Strength

> **Status:** Draft verified via Europe PMC REST API (resultType=core) verbatim abstract, 2026-12-21.  
> **Series:** `fitness / gym-advanced` (`mid`, target `164 s`, portrait `720×1280 @ 30 fps`).  
> **Research question:** How does accumulated fatigue mask strength gains, and how do functional overreaching, non-functional overreaching, and overtraining differ?

## 1. Core Question & Scope
Banister's impulse-response model (Morton et al. 1990; Busso 2003) frames visible performance as fitness minus fatigue. Tapering data (Bosquet 2007, 27 studies) and a barbell squat pilot (Bell 2025, n=8: -41.5% recovery -> +5.2% 1RM at day 14) show performance rebounding as fatigue drops. Meeusen 2013 distinguishes functional vs non-functional overreaching and rare overtraining syndrome.

- **Form / complexity budget (`MGL-009`):** `mid` — Trimmed from original 8-min long sketch to focused 164 s mid explainer (5 terms <= 6).
- **Medical boundary:** General education, not medical advice. Covers healthy adults in resistance training; does not diagnose, treat, or prescribe rehabilitation.

## 2. Verified Sources (Europe PMC REST API `resultType=core`, 2026-12-21)
| Source ID | Citation | Design | Sample (`n`) / Duration | Key Finding (Verbatim Scope) | Preprint / Status |
|---|---|---|---|---|---|
| `morton-banister-1990` | Morton RH, Fitz-Clarke JR, Banister EW. Modeling human performance in running. J Appl Physiol 1990;69(3):1171-1177. | acute-mechanistic | Foundational modeling paper · Training + taper validation | Each training impulse creates two exponentially decaying responses: fitness (slower decay) and fatigue (larger, faster decay). | Peer-reviewed |
| `busso-2003` | Busso T. Variable dose-response relationship between exercise training and performance. Med Sci Sports Exerc 2003;35(7):1188-1195. | controlled-trial | 6 · 15 weeks (3x/wk -> 5x/wk -> detraining) | Adding time-varying fatigue magnitude/duration improved performance fit significantly over simpler fixed-parameter models (SE 6.47 vs 9.20-10.31 W). | Peer-reviewed |
| `meeusen-2013-ots` | Meeusen R, Duclos M, Foster C, et al. Prevention, diagnosis, and treatment of the overtraining syndrome: joint consensus statement of the ECSS and ACSM. Med Sci Sports Exerc 2013;45(1):186-205. | position-stand | ECSS/ACSM Joint Consensus · Consensus guideline | Distinguished functional overreaching (short dip -> rebound higher after recovery) from non-functional overreaching (stagnation/drop with mood/fatigue burden) and overtraining syndrome (prolonged maladaptation). | Peer-reviewed |
| `bell-2025-sqor` | Bell L, Ruddock A, Boriel J, et al. Effects of a 5-Day Back Squat Overreaching Protocol on Strength Performance, Perceived Recovery and Wellness Responses: A Pilot Trial. J Funct Morphol Kinesiol 2025;10(2):227. | controlled-trial | 8 · 5-day squat overreaching + 14-day taper | Perceived recovery crashed -41.5% by day 3 during the 5-day squat overreaching block. | Peer-reviewed |
| `bell-2022-por` | Bell L, Ruddock A, Maden-Wilkinson T, Rogerson D. High-Performance Strength Coaches' Perceptions of Planned Overreaching. Front Sports Act Living 2022;4:893581. | observational | 14 · Qualitative interviews | Coaches used short 7-14 day overreaching pushes 5-8 weeks out from meets, expecting short-term performance dips before rebound — while cautioning against maladaptation risk. | Peer-reviewed |
| `bosquet-2007-taper` | Bosquet L, Montpetit J, Arvisais D, Mujika I. Effects of tapering on performance: a meta-analysis. Med Sci Sports Exerc 2007;39(8):1358-1365. | meta-analysis | 27 studies · Tapering phases | 2-week volume reduction of 41-60% yielded peak performance rebound (ES=0.59 ± 0.33). | Peer-reviewed |

## 3. Evidence-Graded Claims
| Claim | Grade | Kind | Sources | Safe Film Wording |
|---|---|---|---|---|
| `c1` | Every hard training block creates two overlapping responses: slower-decaying fitness and larger, faster-decaying fatigue; displayed performance reflects fitness minus fatigue. | `moderate` | morton-banister-1990, busso-2003 | Think of performance as a simple subtraction: the fitness you built minus the fatigue sitting on top of it. |
| `c2` | Cutting volume allows fatigue to drop faster than fitness, unmasking higher strength performance without adding new muscle during the taper. | `strong` | bosquet-2007-taper, bell-2025-sqor | When you lighten volume for a week or two, fatigue clears faster than fitness fades — letting strength that was already there show up. |
| `c3` | Functional overreaching dips briefly then rebounds higher, whereas non-functional overreaching lingers without rebound and overtraining involves prolonged maladaptation. | `established` | meeusen-2013-ots, bell-2022-por | A short, planned dip that rebounds is functional overreaching. Digging deeper with no bounce-back turns into non-functional overreaching — and true overtraining is rare and much longer. |

## 4. Conflicting Evidence & Nuances
- Bell 2025 has no control group and only 8 trained males.
- Banister parameters vary strongly across individuals and tasks (Busso 2003).
- True overtraining syndrome cannot be diagnosed by one hormone/blood test (Meeusen 2013).

## 5. Do Not Claim
- Do NOT present the Banister formula as an exact biological readout.
- Do NOT label one bad week 'overtraining syndrome'.
- Do NOT skip checking calorie/protein deficit, sleep, and illness.

## 6. Sample, Method & Preprint Caveats
- Banister model originated in running/endurance modeling; treat as conceptual coaching heuristic.
- Bell 2025 pilot has n=8 trained men and no control group.
- Busso 2003 has n=6 untrained endurance subjects.

## 7. Plain-First Language Translation (`MGL-013`)
| Technical / Jargon Term | Plain Everyday First Words |
|---|---|
| Banister model | fitness minus fatigue subtraction picture |
| Preparedness | strength you can actually show today |
| Functional overreaching | short planned dip that rebounds higher |
| Non-functional overreaching | lingering slump with no bounce-back |
| Overtraining syndrome | rare prolonged breakdown needing rest/medical check |

## 8. 3D Scene, Camera, Motion-Graphic & Gym Prop Notes
- **3D rigs verified (`rig3d-check.js`):** `barbell-bench-press, squat-rack`
- **Restrained light gym props (`#E5EBF2` / `#CDD6E2`):** flat bench silhouette, slim rack upright, bumper plate stack
- **Opening camera move:** Tight pull-back reveal from struggling bench bar to full 3-curve Banister plot
- **Opening motion graphic:** Banister 3-curve overlay (fitness minus fatigue = visible performance)
- **Motion-graphic devices:** Banister 3-curve overlay (F, -f, preparedness), weighted-coat fade metaphor, overreaching rebound ladder
- **Visual design notes:** Three bare hairline curves: Electric Teal Fitness, Signal Orange Fatigue, dark-ink Preparedness. Always label curves 'illustrative coaching model' unless plotting Bell 2025 points.
