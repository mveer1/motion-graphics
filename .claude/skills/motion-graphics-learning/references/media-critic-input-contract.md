# Media-Critic Input Contract

## Report discovery in Motion Lab

Consolidated `media-critic` reports live inside each reviewed project's QA folder:

- **Canonical path:** `projects/<category>/<slug>/qa/media-review/media-review.json` (also supports `projects/<slug>/qa/media-review/media-review.json` and versioned `projects/<category>/<slug>/<version>/qa/media-review/media-review.json`).
- **Prose fallback:** `media-review.md` in the same `qa/media-review/` directory, accepted ONLY when `media-review.json` is unavailable and treated as lower-confidence evidence.
- **Excluded files:** Never treat unrelated QA JSON files (`qa/creative-review.json`, `qa/story-review.json`, `qa/fitness-review.json`, `qa/gates.json`, `qa/animatic.json`, `qa/motion/motion-qa.json`, `qa/motion/tweens.json`, `qa/frame-review/report.json`, root `qa/**`) or standalone specialist outputs (`video-review.json`, `audio-review.json`, `narration-review.json`) as primary consolidated reports.
- **Missing or ambiguous location:** If the report location cannot be established or no consolidated reports exist under `projects/**/qa/media-review/`, ask the user for the report path rather than scanning arbitrary directories.

## Preferred input & validation

Every consolidated JSON report must conform to `.claude/skills/media-critic/schemas/media-review.schema.json`, including `"critic": "media-critic"` and all required top-level keys:

| Field | Learning use |
|---|---|
| `status` | Determines whether evidence is `complete`, `partial`, or `blocked`. |
| `target` | Identifies `path_or_slug`, `video_type`, `render_freshness`, and `version_or_fingerprint`. |
| `verdict` | Context only; never a standalone source of rules. |
| `domain_summaries` | Identifies specialist scores/status without treating scores as evidence. |
| `findings` | Primary source of reusable problems, root causes, and corrective lessons. |
| `strengths` | Source of practices worth preserving when they generalize. |
| `coverage` | Limits which domains and intervals may support lessons. |
| `not_assessed` | Prevents assumptions about unreviewed areas. |
| `specialist_integrity` | Flags stale, conflicting, missing, or malformed evidence. |
| `action_sequence` | Clarifies fix dependencies and root-cause ordering. |

For each finding, preserve and cite as available:
- media-level finding ID (`MC-...`);
- source specialist finding IDs and domain/dimension (`V...`, `A...`, `N...`);
- priority and severity;
- timestamps, scene IDs, section IDs, or beat IDs;
- observation, impact, and recommendation;
- `root_cause_category` and `confidence`;
- `synthesis_only` state.

For each strength, preserve its statement, source dimensions, and evidence.

## Evidence & deduplication rules

1. A media-level `MC-...` ID is not interchangeable with a specialist finding ID. Keep both when supplied.
2. Timestamps refer to the reviewed target version, not proof that the whole video was inspected.
3. Use `coverage` and `not_assessed` to limit scope: an unassessed or `not_run` domain is unknown, never a pass.
4. A `partial` report may support lessons only from assessed domains, with lowered confidence when missing domains affect causality.
5. Do not infer recurrence from multiple symptoms inside the same scene, same project, or a re-review of the same project.
6. Avoid processing the same report twice: check cited report paths, `MC-...` finding IDs, and `target.version_or_fingerprint` in `docs/motion-graphics-principles.md` before extracting or appending evidence.
7. If only prose (`media-review.md`) is provided, cite the report filename and heading/section; do not manufacture structured IDs.
8. Numeric scores and verdicts help prioritize inspection but cannot by themselves justify a stored principle.

## What this skill does not do

It does not independently validate every factual claim in the video, re-inspect frames/audio, reproduce specialist rubrics, or mutate projects/renders. It learns strictly from what consolidated `media-critic` reports establish.
