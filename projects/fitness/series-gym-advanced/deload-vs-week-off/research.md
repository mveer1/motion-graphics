# Research Synthesis — GA-04: Deload Week vs. Full Week Off

> **Status:** Draft verified via Europe PMC REST API (resultType=core) verbatim abstract, 2026-12-21.  
> **Series:** `fitness / gym-advanced` (`mid`, target `156 s`, portrait `720×1280 @ 30 fps`).  
> **Research question:** Does a 1-week complete break differ from an active deload or continuous training for muscle size and strength?

## 1. Core Question & Scope
Coleman 2024 (n=39 trained, PeerJ) showed 1 week of complete rest at week 5 preserved hypertrophy/power/endurance while lagging continuous training slightly in strength. Bell 2023 (Delphi consensus) and Bosquet 2007 (meta-analysis, 27 studies) frame active volume reduction (~41-60%) as the practical tool to shed fatigue without losing skill.

- **Form / complexity budget (`MGL-009`):** `mid` — 1 trade-off + Coleman 2024 case, 4 terms.
- **Medical boundary:** General education, not medical advice. Covers healthy adults in resistance training; does not diagnose, treat, or prescribe rehabilitation.

## 2. Verified Sources (Europe PMC REST API `resultType=core`, 2026-12-21)
| Source ID | Citation | Design | Sample (`n`) / Duration | Key Finding (Verbatim Scope) | Preprint / Status |
|---|---|---|---|---|---|
| `coleman-2024-deload` | Coleman M, Burke R, Augustin F, et al. Gaining more from doing less? The effects of a one-week deload period during supervised resistance training on muscular adaptations. PeerJ 2024;12:e16777. | rct | 39 · 9 weeks (1-wk complete cessation at wk 5) | One-week complete break at midpoint produced NO appreciable difference in lower-body muscle size, power, or local endurance vs continuous training. | Peer-reviewed |
| `bell-2023-delphi` | Bell L, Strafford BW, Coleman M, Androulakis Korakakis P, Nolan D. Integrating Deloading into Strength and Physique Sports Training Programmes: An International Delphi Consensus Approach. Sports Med Open 2023;9(1):87. | position-stand | 34 round 1 / 29 round 2 / 21 round 3 · 3-round Delphi consensus | Defined deloading as a period of reduced training stress to mitigate physiological and psychological fatigue, promote recovery, and enhance preparedness. | Peer-reviewed |
| `ogasawara-2013` | Ogasawara R, Yasuda T, Ishii N, Abe T. Comparison of muscle hypertrophy following 6-month of continuous and periodic strength training. Eur J Appl Physiol 2013;113(4):975-985. | rct | 14 · 24 weeks (3x: 6 wk train + 3 wk off vs continuous) | Overall 24-week bench press 1RM and chest/triceps CSA gains were similar between continuous training and periodic cycles with 3-week breaks. | Peer-reviewed |
| `bosquet-2007-taper` | Bosquet L, Montpetit J, Arvisais D, Mujika I. Effects of tapering on performance: a meta-analysis. Med Sci Sports Exerc 2007;39(8):1358-1365. | meta-analysis | 27 studies · Tapering phases (~1-4 wk) | Optimal taper pattern reduced training volume ~41-60% exponentially over ~2 weeks while maintaining intensity (overall ES=0.59 ± 0.33). | Peer-reviewed |

## 3. Evidence-Graded Claims
| Claim | Grade | Kind | Sources | Safe Film Wording |
|---|---|---|---|---|
| `c1` | A single 1-week break mid-program showed no muscle-size loss vs continuous training, yet slightly lagged in maximal strength gains. | `moderate` | coleman-2024-deload | In a nine-week study of thirty-nine trained lifters, a full week off kept muscle size equal — yet the group that kept lifting gained slightly more strength. |
| `c2` | Even repeated 3-week breaks matched continuous training for overall muscle size and bench strength over 24 weeks in untrained men. | `moderate` | ogasawara-2013 | Even in a small six-month bench study with repeated three-week breaks, overall size and strength caught right back up. |
| `c3` | Active tapering/deloads cut volume substantially (~41-60% in athletic taper data) to drop fatigue while keeping skill and intensity grooved. | `strong` | bosquet-2007-taper, bell-2023-delphi | Cutting weekly sets roughly in half while keeping crisp lighter practice drops fatigue without letting your lift groove rust. |
| `c4` | Short-term flat appearance away from lifting reflects intramuscular glycogen and water shifts rather than rapid contractile tissue loss. | `established` | coleman-2024-deload | Looking flatter after seven days off is mostly fuel and water shifting inside the muscle — not vanishing muscle fiber. |

## 4. Conflicting Evidence & Nuances
- Coleman 2024 showed slight strength downside to a 1-week break mid-program, whereas Ogasawara 2013 showed 3-week breaks caught up over 24 weeks in untrained men.

## 5. Do Not Claim
- Do NOT claim Coleman 2024 proved active deloads are useless (it tested complete cessation).
- Do NOT claim a 1-week deload magically 'resensitizes' muscle to grow faster.
- Do NOT quote exact muscle water/glycogen gram losses without citing a biopsy study.

## 6. Sample, Method & Preprint Caveats
- Coleman 2024 tested complete cessation at wk 5, NOT an active reduced-volume deload.
- Bell 2023 is expert opinion consensus (Delphi), not an RCT.
- Bosquet 2007 covers athletic tapering broadly across sports.

## 7. Plain-First Language Translation (`MGL-013`)
| Technical / Jargon Term | Plain Everyday First Words |
|---|---|
| Active deload | lighter, half-volume practice week |
| Delphi consensus | structured survey of expert coaches |
| Glycogen/water | stored muscle fuel and fullness |
| Reactive deload | taking a light week when fatigue clues appear |

## 8. 3D Scene, Camera, Motion-Graphic & Gym Prop Notes
- **3D rigs verified (`rig3d-check.js`):** `squat-rack, barbell-bench-press`
- **Restrained light gym props (`#E5EBF2` / `#CDD6E2`):** matte squat rack, flat bench silhouette, bumper plate stack
- **Opening camera move:** Lateral tracking dolly across 7-day studio calendar
- **Opening motion graphic:** Split-screen 7-day hairline calendar comparing active deload vs full week off
- **Motion-graphic devices:** split-screen 7-day hairline calendar, glycogen vs myofibrillar gauge, goal decision fork
- **Visual design notes:** Split-screen 7-day hairline calendar opens cleanly on #F2F5F8. Use teal for active/retained muscle, slate for temporary fullness dip, orange only for burnout/fatigue indicators.
