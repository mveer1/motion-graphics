# Media Critic — Consolidated Result Contract

Return one JSON object conforming to `schemas/media-review.schema.json` when machine-readable output is requested.

## Required top-level fields

- `critic`: exactly `media-critic`.
- `status`: `complete`, `partial` or `blocked`.
- `target`: the canonical target used for synthesis.
- `verdict`: the overall categorical verdict, release recommendation, confidence and summary.
- `domain_summaries`: one entry each for video, audio and narration, preserving their separate scores and statuses.
- `findings`: all consolidated findings, sorted by priority and audience impact.
- `strengths`: specific, evidence-supported strengths with specialist provenance.
- `specialist_integrity`: any missing, malformed, stale, conflicting or scope-violating specialist output.
- `coverage`: actual delegation mode, specialist attempts and reviewed materials.
- `not_assessed`: material areas that remain unknown or unreviewed.
- `action_sequence`: ordered fix tasks that translate the ranked findings into an execution plan.

## Domain summaries

A domain summary must preserve the specialist's score without changing its meaning. `weighted_0_to_100`, `weighted_0_to_10`, `applicable_weight`, `confidence` and `overall_status` should be copied from the specialist report. For a missing/blocked report, score fields are null and `overall_status` is null. `report_reference` identifies the unchanged original report when a file was created; otherwise use null and state how the report was retained in coverage notes.

## Consolidated finding contract

Each finding includes:

- a new media-level ID (`MC-001`, `MC-002`, ...);
- priority P0–P3;
- retained severity;
- domain (`video`, `audio`, `narration` or `cross_modal`);
- one or more source specialist finding references;
- time bounds when supported;
- observation, impact and specific recommendation;
- likely owner and root-cause category;
- confidence and whether the issue is a synthesis-only cross-modal conclusion.

For a merged finding, list every supporting specialist finding. Do not include a source ID unless it exists in the actual specialist report.

## Verdict semantics

- `strong`: no material blockers; only polish or optional improvements remain.
- `usable_with_revisions`: viable, but targeted revisions are required to meet the brief.
- `needs_substantial_work`: major issues or widespread structural problems materially undermine the experience.
- `fail_critical_issue`: at least one confirmed critical/release-blocking issue remains unresolved.

Release recommendation mapping:

- `ready`: normally only with `strong`.
- `ready_after_polish`: strong/usable with only non-blocking refinements.
- `revise_before_release`: usable with revisions or needs substantial work.
- `hold`: fail critical issue.

Do not use `strong` when a required domain is not assessed. The overall `status` may be partial while a specific confirmed issue still justifies a conservative verdict.

## Score policy

There is deliberately no `overall_score`. Domain rubrics use different dimensions and weights. Do not average their scores. A user-weighted composite, if explicitly requested, must be shown separately in prose and must identify the user-specified weights; it is not part of the default schema.

## Severity and priority

- `severity` is copied from the specialist finding or justified cross-modal assessment.
- `priority` expresses fix order: P0 blocker, P1 high, P2 medium, P3 polish.
- Preserve original severity when combining duplicates. If a cross-modal interaction changes priority, explain why in `impact`.

## Integrity and coverage

Record actual delegation mode and actual reports. Do not list unavailable tools as used. Missing reports, target-version mismatches, invalid JSON or unverified spoken content must be visible. Do not silently omit a specialist because it produced no findings; an empty complete report differs from a missing report.
