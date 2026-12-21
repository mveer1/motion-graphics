# Research Synthesis — GA-08: Where Hard Work Turns Into Junk Volume

> **Status:** Draft verified via Europe PMC REST API (resultType=core) verbatim abstract, 2026-12-21.  
> **Series:** `fitness / gym-advanced` (`mid`, target `148 s`, portrait `720×1280 @ 30 fps`).  
> **Research question:** Where do per-session diminishing returns set in, and how does splitting volume across days compare to marathon sessions?

## 1. Core Question & Scope
Remmert/Pelland 2026 (Sports Med) estimated diminishing returns per session with PUOS ~2 direct sets (strength) and ~11 fractional sets (hypertrophy). Schoenfeld 2019 (25 studies) found frequency neutral when volume is equated, meaning splitting 12 sets into 6+6 keeps output fresher. Barbalho 2019 (PMID:30779716) is RETRACTED and explicitly excluded.

- **Form / complexity budget (`MGL-009`):** `mid` — 1 mechanism + 1 split-week case, 3 terms.
- **Medical boundary:** General education, not medical advice. Covers healthy adults in resistance training; does not diagnose, treat, or prescribe rehabilitation.

## 2. Verified Sources (Europe PMC REST API `resultType=core`, 2026-12-21)
| Source ID | Citation | Design | Sample (`n`) / Duration | Key Finding (Verbatim Scope) | Preprint / Status |
|---|---|---|---|---|---|
| `remmert-2026-session` | Remmert JF, Pelland JC, Robinson ZP, Hinson SR, Zourdos MC. Is There Too Much of a Good Thing? Meta-regressions of the Effect of Per-Session Volume on Hypertrophy and Strength: A Systematic Review. Sports Med 2026. | systematic-review-meta-analysis | Multi-level meta-regression review · Adjusted for duration & training status | Positive dose-response for per-session volume on both strength and hypertrophy with diminishing returns. | Peer-reviewed |
| `schoenfeld-2019-freq` | Schoenfeld BJ, Grgic J, Krieger J. How many times per week should a muscle be trained to maximize muscle hypertrophy? A systematic review and meta-analysis. J Sports Sci 2019;37(11):1286-1295. | systematic-review-meta-analysis | 25 studies · Multi-week RT trials | No significant difference in hypertrophy between higher and lower weekly frequency when total weekly volume is equated. | Peer-reviewed |
| `schoenfeld-2017-vol` | Schoenfeld BJ, Ogborn D, Krieger JW. Dose-response relationship between weekly resistance training volume and increases in muscle mass. J Sports Sci 2017;35(11):1073-1082. | systematic-review-meta-analysis | 15 studies / 34 groups · Multi-week trials | Graded positive dose-response for weekly sets (P=0.002). | Peer-reviewed |
| `brigatto-2022-highvol` | Brigatto FA, Lima LEM, Germano MD, Aoki MS, Braz TV, Lopes CR. High Resistance-Training Volume Enhances Muscle Thickness in Resistance-Trained Men. J Strength Cond Res 2022;36(1):22-30. | rct | 27 (9 per group: 16, 24, 32 sets/wk) · 8 weeks | 32 weekly sets yielded larger lower-body 1RM and vastus lateralis/triceps thickness gains than 16 sets/wk. | Peer-reviewed |
| `dankel-2017-freq` | Dankel SJ, Mattocks KT, Jessee MB, et al. Frequency: The Overlooked Resistance Training Variable for Inducing Muscle Hypertrophy? Sports Med 2017;47(5):799-805. | narrative-review | Hypothesis / review paper · N/A | Proposed spreading sets across more days per week rather than piling excessive sets into one marathon session to stimulate protein synthesis more frequently with lower per-session fatigue. | Peer-reviewed |
| `ralston-2017-str` | Ralston GW, Kilgore L, Wyatt FB, Baker JS. The Effect of Weekly Set Volume on Strength Gain: A Meta-Analysis. Sports Med 2017;47(12):2585-2601. | meta-analysis | 9 studies / 61 groups · Multi-week trials | Medium and high weekly sets beat low weekly sets for strength (ES 0.15-0.18). | Peer-reviewed |

## 3. Evidence-Graded Claims
| Claim | Grade | Kind | Sources | Safe Film Wording |
|---|---|---|---|---|
| `c1` | Per-session volume exhibits diminishing returns — detectable superiority plateaued around ~2 direct sets for strength and ~11 fractional sets for hypertrophy (Remmert 2026). | `strong` | remmert-2026-session | A twenty twenty-six Sports Medicine review found extra sets in one session fade fast — around two direct sets for strength and roughly eleven fractional sets for muscle growth. |
| `c2` | Frequency itself shows little magic when total weekly volume is matched (Schoenfeld 2019, 25 studies), so splitting 12 sets across 2 days simply keeps each set fresher. | `strong` | schoenfeld-2019-freq, dankel-2017-freq | Training twice a week doesn't magically double growth at the same weekly total — it just lets you trade twelve beat-up sets for two fresher six-set workouts. |
| `c3` | Do NOT confuse well-recovered high-volume work with 'junk volume' — Brigatto 2022 saw gains up to 32 weekly sets in an 8-week push. | `moderate` | brigatto-2022-highvol | High volume isn't automatically junk if you recover and stay strong — one eight-week study even grew more muscle at thirty-two sets than sixteen. |

## 4. Conflicting Evidence & Nuances
- Brigatto 2022 showed trained men still gained more at 32 weekly sets vs 16 over 8 weeks, showing high-volume tolerance differs across individuals and short blocks.
- Remmert 2026 noted insufficient very-high per-session data to prove an outright negative cliff.

## 5. Do Not Claim
- Do NOT cite Barbalho et al. 2019 (PMID:30779716) — officially RETRACTED in Europe PMC.
- Do NOT claim sets past 10/week build zero muscle or shrink you.
- Do NOT present ~6-10 sets/session as a rigid physiological wall.

## 6. Sample, Method & Preprint Caveats
- EXCLUDED RETRACTED PAPER: Barbalho M et al. 2019 MSSE 51(3):515-522 (PMID:30779716, DOI:10.1249/mss.0000000000001818) is marked 'Retracted Publication' in Europe PMC pubTypeList — zero claims rely on it.
- Remmert 2026 PUOS depends on assumed 0.5 indirect-set weighting.
- Brigatto 2022 n=9/group over 8 weeks.

## 7. Plain-First Language Translation (`MGL-013`)
| Technical / Jargon Term | Plain Everyday First Words |
|---|---|
| PUOS | point where extra sets fade below noticeable gains |
| Fractional sets | direct plus half helper overlap |
| Junk volume | tired tail sets with poor tension and high recovery cost |
| Training frequency | how many days per week you hit a muscle |

## 8. 3D Scene, Camera, Motion-Graphic & Gym Prop Notes
- **3D rigs verified (`rig3d-check.js`):** `barbell-bench-press, leg-extension`
- **Restrained light gym props (`#E5EBF2` / `#CDD6E2`):** flat bench + matte rack, dumbbell rack silhouette
- **Opening camera move:** Low-angle lateral orbit around bench press stations
- **Opening motion graphic:** Per-set output decay vs climbing fatigue cost bar-curve (Sets 1-12)
- **Motion-graphic devices:** per-set decay vs fatigue cost bar-curve, 12-set marathon vs 6+6 split timeline, 3 junk-set warning signals
- **Visual design notes:** Per-set vertical bars step smoothly from tall Electric Teal down to short Signal Orange. Animate 12-stack cleanly parting into Mon 6 + Thu 6.
