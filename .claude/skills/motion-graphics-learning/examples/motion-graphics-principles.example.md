# Motion Graphics Principles (Illustrative Example)

> **Note:** Illustrative format example only — project paths and IDs below are fictional examples showing entry structure, not live workspace principles.

## Always

<!-- MGL-BEGIN MGL-001 -->
### MGL-001 — Verify displayed chart values against spoken figures

- **Type:** Always
- **Rule:** Always verify displayed chart values and labels against the values stated in the narration and source calculation before rendering.
- **Applies when:** A scene includes charts, plotted comparisons, or numerical callouts.
- **Reason:** A visual/narration numeric mismatch teaches the wrong relationship even when the script itself is accurate.
- **Scope:** Global
- **Status:** Validated
- **Confidence:** High
- **Evidence count:** 2 reports / 2 projects
- **First observed:** 2026-10-18
- **Last reinforced:** 2026-11-30
- **Related docs:** [`docs/short-form-lessons.md`](short-form-lessons.md)
- **Evidence:**
  - `projects/finance/example-a/qa/media-review/media-review.json` — target `projects/finance/example-a/renders/portrait/final.mp4` (`fp:ex-a001`); `MC-004`; source `V-012`; video; 00:21–00:28; plotted value contradicted the narrated value.
  - `projects/science/example-b/qa/media-review/media-review.json` — target `projects/science/example-b/renders/landscape/final.mp4` (`fp:ex-b001`); `MC-002`; source `N-003`; cross_modal; 01:04–01:12; caption/chart callout conflicted with the spoken explanation.

<!-- MGL-END MGL-001 -->

## Prefer

<!-- MGL-BEGIN MGL-002 -->
### MGL-002 — Use progressive reveals for dependent stages

- **Type:** Prefer
- **Rule:** Prefer revealing one stage at a time when the order or dependency between stages is central to understanding.
- **Applies when:** Explaining a multi-step mechanism, process, or causal sequence.
- **Reason:** Staged reveals keep visual and spoken causal order aligned rather than overloading the viewer on entry.
- **Scope:** Context-specific
- **Status:** Candidate
- **Confidence:** Medium
- **Evidence count:** 1 report / 1 project
- **First observed:** 2026-11-30
- **Last reinforced:** 2026-11-30
- **Related docs:** [`docs/explanation-devices.md`](explanation-devices.md)
- **Evidence:**
  - `projects/history/example-c/qa/media-review/media-review.json` — target `projects/history/example-c/renders/portrait/final.mp4` (`fp:ex-c001`); `MC-006`; source `N-009`; narration; 00:32–00:45; the report recommended explaining stages sequentially.

<!-- MGL-END MGL-002 -->

## Refrain

_No principles recorded._

## Never

_No principles recorded._
