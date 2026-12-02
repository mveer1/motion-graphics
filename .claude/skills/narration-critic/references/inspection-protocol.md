# Narration Critic — Inspection Protocol

## 1. Resolve review stage

| Mode | What can be claimed |
|---|---|
| `rendered_content` | The actual delivered wording can be reviewed if a verified transcript, checked captions or other reliable representation of the spoken content is available. |
| `script_stage` | The approved script can be reviewed; no claim about the final render is permitted. |
| `project_stage` | Available narration assets, outline and source materials can be reviewed; gaps and render status must be explicit. |

If a rendered video is provided without a transcript, inspect the accessible project assets and determine whether a trustworthy transcript can be produced with available tools. Do not silently substitute the planned script for the delivered words.

## 2. Discover available inputs

Inspect relevant files, not the whole repository. Typical candidates:

- `AGENTS.md`, `CLAUDE.md`, `project.json`, `brief.json`.
- `src/narration.json`, approved scripts and versioned narration files.
- Outline, beat map, storyboard, scene metadata and section/segment manifests.
- `.srt`, `.vtt`, transcript text, word timing JSON or caption exports.
- Research dossier, references, citations, glossary and supplied source documents.
- Existing script lint, readability, timing and creative-intelligence reports.

Verify file freshness where possible. A stale script or caption file must not be treated as current without qualification.

## 3. Verify delivered wording

When reviewing a render:

1. Prefer a transcript or captions tied to the current render.
2. Check whether the transcript was generated from the actual spoken track or merely exported from the planned script.
3. Compare the transcript against the narration source where useful.
4. Identify missing lines, altered terms, dropped qualifiers or section-order differences.
5. If using ASR, flag uncertain proper nouns, acronyms, technical terms and low-confidence spans for verification.

The critic may use a transcription tool if installed and permitted, but must not install tools or claim verification it did not perform. Audio critic remains responsible for pronunciation execution and vocal performance.

## 4. Build the narrative map

Before grading, map the major beats with:

- section/beat identifier and time range if available;
- audience question or need;
- concept being introduced;
- prerequisite concepts;
- explanation or mechanism;
- example/analogy/application;
- transition to the next beat;
- promised payoff or takeaway.

A brief outline is enough. The purpose is to inspect the learning/story arc rather than score isolated sentences in a vacuum.

## 5. Coverage strategy

For short-form material, review the whole script/transcript. For mid/long-form material:

- Inspect the full outline or transcript structure.
- Review each major section, including opening and ending.
- Sample the actual delivered wording across the complete duration, not only the opening.
- Inspect especially dense, technical, surprising or high-stakes passages.
- Check every major transition and any passage associated with a critical claim.
- Record reviewed intervals and any gaps.

If time or tool limits force sampling, set status to `partial` unless the sampled evidence still supports a full assessment of the specific dimension. Do not imply full coverage.

## 6. Conceptual pacing analysis

Use transcript timing, captions, section timestamps or word timings only when available. Useful checks include:

- new technical terms per beat or short interval;
- number of new claims or causal steps before the first example;
- time between introducing a term and explaining it;
- amount of time between a claim and its illustration or recap;
- long stretches with no signposting or re-orientation;
- repeated ideas that add no new understanding.

These are diagnostic indicators, not universal thresholds. State the interval and counting method if citing counts. Do not use words-per-minute as the main measure of teaching quality. Do not infer vocal delivery or visual dwell quality from transcript timing.

## 7. Source-fidelity review

Create a small claim ledger for consequential claims where source material is provided:

| Claim / segment | Project source | Review status | Notes |
|---|---|---|---|
| Short claim paraphrase | File/page/URL/approved glossary | Supported / contradicted / unsupported / overstated / underqualified / unverified | Context and qualification |

Prioritize claims that drive the central lesson or could materially affect user decisions. Record source references. Do not claim external verification if only project documents were inspected. If external research is specifically requested, keep research sources distinct from project-provided sources.

## 8. Tool guidance

Discover tools before use. There is no mandatory CLI dependency. Shell examples are optional and only for tools actually installed.

```bash
command -v ffprobe
command -v ffmpeg
command -v whisper
command -v python3
```

A repository may provide script lint or narration analysis tools. Check its own `--help` and project documentation before invoking. Existing lint output is evidence or a diagnostic, not the final editorial judgement.

Do not assume a particular TTS provider, transcript generator, token counter or readability package exists. Do not install dependencies during a review.

## 9. Score discipline

- Each scored dimension needs evidence and a rationale.
- Use `not_assessed` for insufficient evidence; `not_applicable` only for genuinely irrelevant dimensions.
- Normalize scores over applicable weights only.
- Lower confidence for inferred audience, absent source material, stale files, unverified ASR or partial timeline coverage.
- Findings should include a specific location and actionable recommendation whenever possible.
- Keep the finding set prioritized. Do not turn every line-edit preference into a major issue.

## 10. Non-mutation

Do not edit scripts, regenerate narration, call TTS, render the video, alter captions or write derived assets into tracked project directories. The review is read-only unless the user explicitly requests implementation.
