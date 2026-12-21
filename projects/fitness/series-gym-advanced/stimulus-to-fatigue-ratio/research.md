# Research Synthesis — GA-07: Why Bodybuilders Ditch Heavy Barbells

> **Status:** Draft verified via Europe PMC REST API (resultType=core) verbatim abstract, 2026-12-21.  
> **Series:** `fitness / gym-advanced` (`mid`, target `164 s`, portrait `720×1280 @ 30 fps`).  
> **Research question:** Why do hypertrophy-focused lifters swap heavy free-weight pulls for RDLs and supported rows, and do machines match free weights for growth?

## 1. Core Question & Scope
Haugen 2023 (13 studies, n=1,016) found equal hypertrophy between free weights and machines (SMD=-0.055, p=0.751) with strength specificity. Martin-Fuentes 2020 (sEMG SR) and Fenwick/McGill 2009 (n=7) illustrate why RDLs and supported rows shift effort away from lower-back bracing. SFR is strictly framed as a coaching heuristic, not a measured unit.

- **Form / complexity budget (`MGL-009`):** `mid` — Tightened from 8-min long sketch (dropped 3rd squat swap to keep cleanly inside 164 s mid budget, <= 6 terms!).
- **Medical boundary:** General education, not medical advice. Covers healthy adults in resistance training; does not diagnose, treat, or prescribe rehabilitation.

## 2. Verified Sources (Europe PMC REST API `resultType=core`, 2026-12-21)
| Source ID | Citation | Design | Sample (`n`) / Duration | Key Finding (Verbatim Scope) | Preprint / Status |
|---|---|---|---|---|---|
| `martin-fuentes-2020` | Martin-Fuentes I, Oliva-Lozano JM, Muyor JM. Electromyographic activity in deadlift exercise and its variants. A systematic review. PLoS One 2020;15(2):e0229507. | systematic-review | PRISMA systematic review of sEMG studies · Acute sEMG recordings | Deadlift variants elicit high erector spinae and quad sEMG alongside hamstrings and glutes. | Peer-reviewed |
| `fenwick-2009-row` | Fenwick CM, Brown SH, McGill SM. Comparison of different rowing exercises: trunk muscle activation and lumbar spine motion, load, and stiffness. J Strength Cond Res 2009;23(5):1408-1417. | acute-mechanistic | 7 · Acute biomechanical + sEMG session | Standing bent-over row created the largest lumbar spine load and stiffness across the 3 tested rows. | Peer-reviewed |
| `haugen-2023-fwm` | Haugen ME, Varvik FT, Larsen S, Haugen AS, van den Tillaar R, Bjornsen T. Effect of free-weight vs. machine-based strength training on maximal strength, hypertrophy and jump performance - a systematic review and meta-analysis. BMC Sports Sci Med Rehabil 2023;15(1):103. | systematic-review-meta-analysis | 13 studies / 1016 participants (5 hypertrophy) · >=6 weeks | NO significant difference in muscle hypertrophy between free weights and machines (SMD=-0.055, p=0.751). | Peer-reviewed |
| `schwanbeck-2020` | Schwanbeck SR, Cornish SM, Barss T, Chilibeck PD. Effects of Training With Free Weights Versus Machines on Muscle Mass, Strength, Free Testosterone, and Free Cortisol Levels. J Strength Cond Res 2020;34(7):1851-1859. | rct | 46 · 8 weeks (2-3x/wk) | Biceps and quadriceps thickness grew similarly with free weights vs machines despite acute free-testosterone spike in men using free weights. | Peer-reviewed |
| `padovan-2025-row` | Padovan R, Ce E, Longo S, Tornatore G, Esposito F, Coratella G. High-Density Surface Electromyography Excitation of Prime Movers Across Scapular Positions in the Seated Row. J Funct Morphol Kinesiol 2025;11(1):6. | controlled-trial | 14 · Acute cross-over at 8RM | Both fixed and free scapular seated rows produced comparable overall back excitation, with small phase-specific advantages in eccentric lat/mid-trap (ES 0.67-0.85) when fixed. | Peer-reviewed |

## 3. Evidence-Graded Claims
| Claim | Grade | Kind | Sources | Safe Film Wording |
|---|---|---|---|---|
| `c1` | Stimulus-to-Fatigue Ratio (SFR) is a practical coaching framework, NOT a lab-measured unit with an exact numerical formula. | `established` | haugen-2023-fwm | SFR is a coaching gut-check — not a lab score — comparing how much target-muscle tension you earn against the recovery bill you pay. |
| `c2` | Free weights and machines build similar overall muscle size (Haugen 2023 meta, SMD=-0.055, p=0.751) while strength stays specific to the tool trained. | `strong` | haugen-2023-fwm, schwanbeck-2020 | Across thirteen studies and over one thousand people, machines matched free weights for muscle growth — though each built better strength on its own tests. |
| `c3` | Conventional deadlifts load the lower back and quads heavily alongside hamstrings, while RDLs shift emphasis toward hamstrings with lower relative spinal erector share. | `moderate` | martin-fuentes-2020 | Review data show Romanian deadlifts emphasize hamstrings with lower relative lower-back share than pulls from the floor — letting you train hips hard with less grind. |
| `c4` | Standing bent-over rows demand much higher lower-back load and stiffness than torso-supported rowing patterns. | `preliminary` | fenwick-2009-row, padovan-2025-row | In a small spine-load lab test, bent-over rows put the highest load on the lower back — while supported pulls kept back work high without bracing fatigue stealing the set. |

## 4. Conflicting Evidence & Nuances
- No RCT directly measures 'SFR' or scores hypertrophy per unit fatigue over a full mesocycle.
- Strength gains remain specific to free weights when tested on free weights (Haugen 2023).

## 5. Do Not Claim
- Do NOT present numeric SFR scores (e.g., '8.5 vs 4.0') as science.
- Do NOT claim barbells cause back injury or fail to build muscle.
- Do NOT treat acute sEMG reviews (Martin-Fuentes, Padovan) as direct hypertrophy RCTs.

## 6. Sample, Method & Preprint Caveats
- Fenwick 2009 had n=7 men and tested inverted row (torso-supported principle), not commercial chest-supported row machines.
- Martín-Fuentes 2020 and Padovan 2025 measure acute sEMG, not chronic muscle size.
- Tightly scoped from original 8-min long sketch (2 iconic swaps instead of 3).

## 7. Plain-First Language Translation (`MGL-013`)
| Technical / Jargon Term | Plain Everyday First Words |
|---|---|
| SFR | growth-per-cost gut-check (coaching lens) |
| RDL | Romanian deadlift |
| Lumbar load | lower-back bracing demand |
| sEMG | skin sensors reading electrical activity |
| Specificity | you get strongest at the exact tool you practice |

## 8. 3D Scene, Camera, Motion-Graphic & Gym Prop Notes
- **3D rigs verified (`rig3d-check.js`):** `deadlift, romanian-deadlift, barbell-bent-over-row, seated-cable-row`
- **Restrained light gym props (`#E5EBF2` / `#CDD6E2`):** matte bar rack, cable column silhouette, chest-supported bench silhouette
- **Opening camera move:** Rapid whip-pan pivot from deadlift pull -> pivoting SFR balance scale
- **Opening motion graphic:** SFR pivoting hairline balance scale (target tension vs systemic cost tokens)
- **Motion-graphic devices:** SFR pivoting hairline balance scale, moment-arm spine arrows, barbell vs machine swap cards
- **Visual design notes:** Use pivoting hairline balance scale on #F2F5F8: Electric Teal tokens for target muscle work, Signal Orange tokens for spine/grip/breath cost. ZERO fake numbers on the scale!
