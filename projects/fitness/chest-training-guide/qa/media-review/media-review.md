# Consolidated Media Review: How Chest Workouts Actually Work (`chest-training-guide`)

- **Target:** `projects/fitness/chest-training-guide` (`renders/landscape/final.mp4`, `1280x720`, `30 fps`, `166.90s`, SHA-256 `38363b27...`)
- **Overall Verdict:** `usable_with_revisions` | **Recommendation:** `revise_before_release` | **Confidence:** `high`

## Domain Scores (Reported Separately)
| Domain | Score | Status | Findings | Notes |
|---|---:|---|---:|---|
| Video | **76.8 / 100** (7.68/10) | `usable_with_revisions` | 3 (after V-001..V-012 rebuild) | All 12 initial render/seam/rig defects resolved; upstream G3 `barbell-bench-press` IK check & easing polish remain |
| Audio | **82.2 / 100** (8.22/10) | `strong` | 3 | Clean `-17.0 LUFS` / `-1.4 dBTP` mix, verified pronunciation; `fallback_used: true` (local Kokoro `0.9.4`) |
| Narration | **67.6 / 100** (6.76/10) | `usable_with_revisions` | 9 (`F-01`..`F-09`) | Strong scientific guardrails & paired structure; major compression in `s10` and undefined terms in `s2/s5/s7/s8/s10` |

## Prioritized Action Sequence
1. **P1 (`MC-001`):** Fix upstream `barbell-bench-press` lockout reach (`0.3` units beyond reach) in `src/studio/kits/fitness/exercises3d.js`, release via `kit-release`, and re-run `fitness-gates.py`.
2. **P1 (`MC-002`, `MC-003`):** During any v2 script pass, clarify undefined terms (`near failure`, `split sets`, `scaled push-ups`, `hard sets`) and split/slow `s10` meta-analysis packing (`144.375s` zero-gap juncture).
3. **P2 (`MC-004`, `MC-005`, `MC-006`):** Refine `s3`/`s8` study scoping precision, vary study-count sentence openers, run `VoiceStudio` when available (`fallback_used: true` notice), and complete human G1/G3 review (`qa/fitness-signoff.json`).
4. **P3 (`MC-007`, `MC-008`):** Scope white SVG text halo away from dark badges, pad `s5` right metric bars `+12px`, and soften linear UI fades.
