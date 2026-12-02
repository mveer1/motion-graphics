# Delegation Contract

## Purpose

This contract makes the three specialist calls independent, repeatable and machine-readable.

## Shared request envelope

Provide every specialist the same common envelope:

```json
{
  "review_id": "<stable review identifier>",
  "canonical_target": {
    "type": "rendered_video",
    "path_or_slug": "<exact path or project slug>",
    "title": "<title or null>",
    "duration_seconds": 123.4,
    "render_freshness": "current",
    "version_or_fingerprint": "<known value or null>"
  },
  "context": {
    "platform": "<known value or null>",
    "video_type": "short|mid|long|unknown",
    "audience": "<known value, assumption or unknown>",
    "purpose": "<known value or unknown>",
    "user_emphasis": ["<specific user priorities>"],
    "constraints": ["<review constraints>"]
  },
  "project_guidance": ["<actual inspected instruction files>"]
}
```

This is a transfer envelope, not a replacement for the individual specialist schemas. Each specialist returns its own complete report object.

## Specialist-specific instructions

### `video-critic`

Review the actual rendered visual output where available, including motion sequences. Use the visual rubric and evidence protocol. Do not score narration, audio quality or voice performance. Return `video-review.json` or the full schema-conforming JSON object.

### `audio-critic`

Inspect and listen to the actual final mix where available. Measurements do not substitute for listening-dependent judgments. Do not score visual craft or conceptual explanation. Return `audio-review.json` or the full schema-conforming JSON object.

### `narration-critic`

Review the actual delivered words for a rendered-content review; distinguish script-stage from verified rendered content. Judge teaching and conceptual pacing, not acoustic voice delivery or visual timing. Return `narration-review.json` or the full schema-conforming JSON object.

## Independence protocol

1. All specialists receive the same target identity and version.
2. Each performs its first pass without seeing the other specialists' findings.
3. Each produces its own evidence, scores, findings, strengths, coverage and not-assessed declarations.
4. Only after first-pass reports are captured may the orchestrator share relevant sibling findings for targeted reconciliation.
5. Any second-pass amendment must be recorded as an amendment or updated report; preserve the original result if auditability matters.

## Execution modes

Record the actual mode:

- `parallel`: all three were independently delegated concurrently.
- `sequential`: all three were independently run in sequence.
- `direct`: the orchestrator executed each specialist workflow directly because no subagent mechanism was available.
- `mixed`: more than one execution mode was used.
- `unavailable`: no specialist workflow could be run.

Do not call an ordinary tool call a subagent. Do not claim a skill ran simply because its file was read.

## Dependency and failure handling

- Missing skill: mark that domain `not_run`; include the missing dependency in `specialist_integrity` and `not_assessed`.
- Tool unavailable: the specialist should return `partial` or `blocked` and explain the missing inspection capability.
- Invalid JSON: request one correction when practical. Do not silently infer omitted fields.
- Target mismatch: re-run on the canonical target where possible. Otherwise do not merge cross-version findings as same-render findings.
- Partial coverage: preserve the specialist's status and coverage. Never upgrade it to complete in synthesis.
- Timeout or interrupted subagent: mark the result partial/blocked; do not fabricate the missing report.

## Minimal task prompt pattern

Use a task prompt equivalent to:

> Run your full specialist review for the canonical target and version in the shared review envelope. Follow your installed skill and schema. Inspect only your domain. Do not use sibling reports or infer findings from another critic. Return the complete machine-readable specialist result and record actual coverage, tools and not-assessed areas. Do not modify project assets or render output.
