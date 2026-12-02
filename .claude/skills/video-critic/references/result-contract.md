# Video Critic — Specialist Result Contract

When invoked by `media-critic`, return a structured result that the orchestrator can combine with `audio-critic` and `narration-critic`.

Return one JSON object conforming to `schemas/video-review.schema.json`. Do not include markdown fences around the JSON when machine-readable output is requested. A short human-readable summary may precede it only if the orchestrator permits.

## Rules

- `critic` must be `video-critic`.
- `status` is `complete`, `partial` or `blocked`.
- `score` is a weighted 0–100 value, calculated only from applicable dimensions.
- `dimensions` contains one object for each rubric dimension; use `applicability: "not_applicable"` only when genuinely irrelevant, and `score_1_to_5: null` for N/A.
- Each scored dimension should have at least one evidence item. If evidence is sparse, lower confidence and explain.
- A finding must include a concrete time range or scene identifier whenever possible. Never fabricate one.
- `critical_failures` is empty unless a critical override is triggered under the rubric.
- `handoff_notes` identify possible narration/audio issues for the appropriate sibling critic, but do not score them.
- `not_assessed` explicitly lists audio, narration or other unavailable domains.
- `coverage` describes the actual inspection set and tools that succeeded; do not list planned tools as used.
- Use short, literal observations. Avoid long prose in JSON fields.

## Severity definitions

- `critical`: materially misleading, unusable or release-blocking visual defect.
- `major`: substantially harms comprehension, credibility, continuity, polish or attention.
- `moderate`: noticeable weakness with a meaningful improvement path.
- `polish`: small refinement or optional enhancement.

## Example finding

```json
{
  "id": "V-003",
  "severity": "major",
  "dimension": "V6",
  "time_start_seconds": 42.0,
  "time_end_seconds": 69.0,
  "scene_ids": ["s4", "s5"],
  "observation": "The same runner-left/card-right composition persists across two adjacent scenes.",
  "impact": "The section feels visually repetitive despite introducing a new concept.",
  "recommendation": "Use a character close-up or a full-screen mechanism demonstration for the second concept.",
  "likely_owner": "visual-director",
  "confidence": "high"
}
```
