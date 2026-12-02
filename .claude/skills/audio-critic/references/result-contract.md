# Audio Critic — Specialist Result Contract

When invoked by `media-critic`, return one JSON object conforming to `schemas/audio-review.schema.json`. Do not wrap machine-readable JSON in Markdown fences.

The contract intentionally mirrors `video-critic`'s outer structure so `media-critic` can combine results without bespoke parsing:

- `critic` is `audio-critic`;
- `status` is `complete`, `partial` or `blocked`;
- `score` contains weighted score, confidence, applicable weight and overall status;
- `dimensions` contains A1–A11;
- `critical_failures`, `findings`, `strengths`, `handoff_notes`, `coverage`, `not_assessed` and `summary` follow the same broad conventions as the video critic.

## Rules

- Calculate the weighted score only from dimensions actually scored and applicable.
- Use `not_assessed` when the model cannot listen or the evidence is insufficient. Do not call a dimension N/A merely because the tool is missing.
- Every scored dimension must have at least one supporting evidence item. Evidence source type must be truthful: `listening`, `measurement`, `source_file` or `metadata`.
- Measurements must include the observed value, unit, command/tool or report reference in the observation. Do not invent loudness targets or tolerances.
- Use time ranges whenever possible. If only a stream-level metric exists, use null timestamps and identify the stream.
- `critical_failures` is empty unless a critical override in the rubric is triggered.
- `handoff_notes` identify issues for `narration-critic` or `video-critic` without scoring their domains.
- `not_assessed` explicitly lists visual quality, explanation structure, information density or any unavailable listening-dependent domain.
- `coverage` records the actual audio intervals listened to, streams inspected, metrics run and tools that succeeded. Do not list planned tools as used.
- Keep JSON observations concise and literal. Put richer recommendations in `findings`.

## Severity

- `critical`: release-blocking defect or materially unintelligible/missing/misleading audio.
- `major`: substantially harms intelligibility, delivery, mix balance, credibility or synchronization.
- `moderate`: noticeable weakness with a meaningful improvement path.
- `polish`: small refinement or optional enhancement.

## Example finding

```json
{
  "id": "A-003",
  "severity": "major",
  "dimension": "A8",
  "time_start_seconds": 134.0,
  "time_end_seconds": 146.0,
  "stream_or_stem": "final mix",
  "observation": "The music bed rises during a dense spoken passage and masks several consonants.",
  "impact": "Listeners may miss key terms in the explanation.",
  "recommendation": "Reduce the music level or automate stronger dialogue ducking for this interval.",
  "likely_owner": "audio-mix",
  "confidence": "high"
}
```

## Cross-critic handoffs

Examples:
- “Speech is intelligible, but the number of new concepts per minute appears high; narration-critic should assess cognitive pacing.”
- “The SFX cue is clean and correctly timed to the timeline, but the visual action appears late; video-critic should inspect the scene timing.”
- “The narrator says the technical term clearly; narration-critic should verify whether the term itself is correct in context.”
