# Narration Critic — Specialist Result Contract

When invoked by `media-critic`, return one JSON object conforming to `schemas/narration-review.schema.json`. Do not wrap machine-readable JSON in Markdown fences.

The outer structure follows the conventions used by `video-critic` and `audio-critic` so `media-critic` can consolidate specialist results. Narration-specific evidence and coverage fields describe scripts, transcripts, story maps, timing records and source materials.

## Required rules

- `critic` is `narration-critic`.
- `status` is `complete`, `partial` or `blocked`.
- `target.review_mode` must state `rendered_content`, `script_stage` or `project_stage`.
- `score` contains weighted score, confidence, applicable weight and overall status.
- `dimensions` contains N1–N12, with applicability and evidence for every scored dimension.
- Calculate the weighted score only from dimensions actually scored and applicable: `Σ(weight × score / 5) / Σ(applicable weights) × 100`.
- Use `not_assessed` when the information needed to assess a dimension is missing. Use `not_applicable` only when the dimension genuinely does not apply.
- Evidence `source_type` must identify the actual inspected material. Do not label a planned script as a verified transcript.
- Use time ranges and section/beat IDs where available. Do not fabricate timestamps or IDs.
- `critical_failures` is empty unless a critical override in `teaching-rubric.md` is triggered.
- `handoff_notes` identify audio or visual questions without scoring those domains.
- `coverage` records the materials, sections, transcript/timing sources and tools actually inspected. Do not list planned tools as used.
- `not_assessed` explicitly lists anything material that could not be evaluated, such as delivered wording, source verification or voice performance.

## Review mode semantics

- `rendered_content`: actual delivered words were checked against a reliable transcript/captions or verified spoken-content record.
- `script_stage`: the approved script was reviewed; the final delivered wording was not verified.
- `project_stage`: project-stage materials were reviewed without claiming either a final script or render was fully verified.

## Evidence source types

- `verified_transcript`: transcript checked against the current rendered spoken content.
- `caption_file`: SRT/VTT/captions or word-level captions; indicate whether current and verified.
- `narration_script`: authored/current narration script or narration JSON.
- `outline`: outline, story map, beat map or section plan.
- `brief`: project brief, audience definition, platform or learning objective.
- `research_source`: supplied research dossier, approved glossary, citation or source document.
- `timing_metadata`: word/segment/scene timing used to estimate conceptual density or sequence.
- `metadata`: file/version/duration metadata.
- `external_reference`: external source inspected during an explicitly requested verification task.

## Severity

- `critical`: release-blocking or materially misleading communication defect.
- `major`: substantially harms comprehension, trust, narrative coherence or engagement.
- `moderate`: noticeable weakness with a meaningful improvement path.
- `polish`: small refinement or optional enhancement.

## Finding format

Each finding includes an ID, severity, dimension, observation, impact, recommendation, likely owner and confidence. Add time range and section/beat IDs when possible. Keep the observation literal and concise; put the proposed fix in recommendation.

## Handoff examples

- “The wording introduces the mechanism clearly, but the diagram may not show the same causal sequence; `video-critic` should inspect visual fidelity.”
- “The script has enough conceptual spacing, but the delivered voice may be rushing or flattening emphasis; `audio-critic` should listen to the relevant interval.”
- “The spoken term is appropriate in context; `audio-critic` should verify pronunciation execution.”
- “The spoken explanation says ‘three stages’ while the on-screen labels show four; `video-critic` should inspect the rendered visual, and `media-critic` should reconcile the cross-modal inconsistency.”

## Scope reminder

Do not score visual craft, audio quality, vocal performance, speaking rate or audible pause execution. Do not claim independent fact verification without sources. Do not predict virality or engagement metrics.
