---
name: motion-graphics-learning
description: Learn reusable production principles from media-critic reports. Extract a small number of evidence-backed lessons, classify them as Always, Prefer, Refrain or Never, and add or update entries in docs/motion-graphics-principles.md.
---

# Motion Graphics Learning

## Purpose

Turn completed `media-critic` reports into a small, cumulative library of reusable Motion Lab principles in [`docs/motion-graphics-principles.md`](../../../docs/motion-graphics-principles.md). This skill learns from review evidence; it does not re-review videos, change projects, or blindly convert every criticism into a rule.

## Persistent destination

Maintain exactly one canonical principles file for the repository:

`docs/motion-graphics-principles.md`

Do not use `.agents/knowledge/`. Do not create a second competing principles file. If `docs/motion-graphics-principles.md` is missing, initialize it from `templates/motion-graphics-principles.md`. When using the legacy polarity template layout (`## Always`/`## Prefer`/`## Refrain`/`## Never`) and adding the first entry to an empty section, remove that section's `_No principles recorded._` placeholder.

Do not scatter learned rules across `AGENTS.md`, `CLAUDE.md`, `.github/`, skill files, or multiple indexes during a learning run. Keep repository/runtime/pipeline implementation details and tool caveats in [`docs/motion-graphics-technical-reference.md`](../../../docs/motion-graphics-technical-reference.md) (`MGT-*`), and keep detailed domain techniques, parameters, examples, and historical retros in their existing handbooks (`docs/shot-grammar.md`, `docs/explanation-devices.md`, `docs/personality-and-hooks.md`, `docs/short-form-lessons.md`, `docs/social-media-skills-lessons.md`, `docs/style-templates.md`, `docs/caption-design.md`, `.claude/skills/story-writer/references/lessons.md`), linking to them via `Related docs` rather than duplicating them.

## Review discovery and inputs

Primary input: one or more consolidated `media-critic` JSON reports conforming to `media-critic/schemas/media-review.schema.json`.

Accept a human-readable `media-review.md` report only when `media-review.json` is unavailable in that review folder. Treat prose-only reports as lower-confidence evidence and cite their filename/section rather than inventing finding IDs.

### Canonical repository report location

In Motion Lab, `media-critic` saves consolidated reports per project under:

```text
projects/<category>/<slug>/qa/media-review/media-review.json
```

(or `projects/<slug>/qa/media-review/media-review.json`, or inside a versioned subfolder `projects/<category>/<slug>/<version>/qa/media-review/media-review.json`, alongside `media-review.md` and unchanged specialist reports `video-review.json`, `audio-review.json`, `narration-review.json`).

### Discovery rules

Use `python3 .claude/skills/motion-graphics-learning/scripts/mgl.py discover [--path <path>]` (or inspect directly following the exact same rules):

1. **Explicitly supplied report path:**
   - Accept a direct file path (`media-review.json`, or `media-review.md` only when JSON is unavailable), a `qa/media-review/` folder, or a project folder containing `qa/media-review/media-review.json`.
   - Validate that any JSON file has `"critic": "media-critic"` and required consolidated contract fields (`status`, `target`, `verdict`, `domain_summaries`, `findings`, `strengths`, `coverage`, `not_assessed`, `action_sequence`). Reject unrelated JSON files with a clear error.
2. **Automatic discovery:**
   - When no path is supplied, inspect ONLY the established location `projects/**/qa/media-review/media-review.json` (excluding `archive/` and `renders/history/` unless explicitly requested), falling back to `media-review.md` only when `media-review.json` is absent in that `qa/media-review/` directory.
   - **Ignore unrelated JSON files:** Never ingest `qa/creative-review.json`, `qa/story-review.json`, `qa/fitness-review.json`, `qa/gates.json`, `qa/animatic.json`, `qa/motion/motion-qa.json`, `qa/motion/tweens.json`, `qa/frame-review/report.json`, root `qa/**`, or standalone specialist reports (`video-review.json`, `audio-review.json`, `narration-review.json`) as consolidated learning inputs.
   - **Never search arbitrary directories:** If `projects/` does not exist or no consolidated `media-critic` report is found in the established location, ask the user for the report path rather than scanning unrelated repository folders.
3. **Latest reports and avoiding duplicate processing:**
   - Cross-check discovered reports against existing `Evidence:` citations in `docs/motion-graphics-principles.md` (matching report path, `target.version_or_fingerprint`, and `MC-...` finding IDs). Do not re-process an already-cited report or append duplicate evidence for the same report/finding/fingerprint.
   - When a single project has multiple reviews, pick the latest valid non-`blocked` report (preferring `render_freshness: "current"` and newest timestamp). Note that a newer review of the same project (`updated_render_review`) still counts as the same project for multi-project validation.
   - If exactly one unprocessed report is clearly intended, process it. If multiple unprocessed candidate reports exist across distinct projects and the user did not specify which one(s) (or explicitly ask for all latest unprocessed reports), list the discovered candidates (path, target, status, verdict, timestamp, already-cited state) and ask which report(s) to learn from.

### Required fields to read

Read the consolidated report's:
- `status`, `target` (including `path_or_slug`, `video_type`, `render_freshness`, `version_or_fingerprint`), and `verdict`;
- `domain_summaries` and `not_assessed`;
- `findings` (IDs `MC-...`, priority, severity, domain, `source_findings`, timestamps/scenes/beats, observation, impact, recommendation, `root_cause_category`, confidence, `synthesis_only`);
- `strengths` (`statement`, `source_dimensions`, `evidence`);
- `coverage` and `specialist_integrity`.

The consolidated report is the source of truth for this run. Inspect linked specialist reports (`video-review.json`, `audio-review.json`, `narration-review.json`) only when available and necessary to resolve a material ambiguity. Do not reopen or independently critique the video unless the user explicitly asks for that separate task.

## Workflow

### 1. Validate the input report

- Confirm `"critic": "media-critic"`, target identity, `render_freshness`, and specialist coverage.
- If the report is `blocked`, malformed, or refers to an unknown/stale target, do not create general principles from it; explain the blocker.
- If the report is `partial`, use only assessed domains and explicitly lower confidence where coverage is incomplete.
- Never treat unassessed or missing domains (`not_assessed`, `status: "not_run" | "partial" | "blocked"`) as passing evidence.
- Never create rules from domain scores or overall verdicts alone.

### 2. Extract candidate lessons

For each report:
1. Extract important strengths, weaknesses, and recurring findings.
2. Identify underlying root causes rather than copying surface-level observations.
   - Group symptoms that share the same underlying cause only when the report evidence actually connects them.
   - Use both weaknesses and strengths (a strength can support a positive `Prefer` rule, not an automatic mandatory rule).

### 3. Determine reusability and generalize cautiously

For each candidate lesson, ask:
- Is this a reusable production lesson, or only a one-off fix for this single project?
- Under what explicit condition (`Applies when`) does the lesson hold?
- Which formats, platforms, or content types does it apply to?
- Does it address the root cause rather than a local symptom?
- Could following it blindly harm another video format or genre?

Assign the narrowest justified scope:
- `Global` — applies broadly across Motion Lab production.
- `Format-specific` — applies to a known form/format (e.g., short-form vertical portrait reels).
- `Context-specific` — applies only when a stated creative, narrative, technical, or audience condition holds.

One project is not proof of a `Global` rule unless it exposes a verified objective correctness or integrity safeguard.

### 4. Classify the lesson

Assign exactly one type (`Applies when` is mandatory for every entry):

- **Always** — a mandatory process or quality check that must run whenever its condition applies. Prefer verifiable safeguards over aesthetic mandates.
- **Prefer** — a recommended creative or production approach under stated conditions. Default type for subjective design or craft guidance.
- **Refrain** — a pattern that commonly harms quality in a defined situation unless justified.
- **Never** — a non-negotiable correctness, safety, trust, or integrity constraint. Do not use `Never` for subjective taste, style preferences, or a single subjective observation.

### 5. Assign Candidate or Validated status (and Confidence)

Assign one status:
- `Candidate` — supported by one project, one subjective observation, partial/indirect coverage, or uncertain generalization.
- `Validated` — supported by recurring independent evidence across **at least two distinct projects**, OR by an objective and independently verifiable correctness, safety, or integrity failure that justifies a general safeguard.

Multiple findings within the same scene, same project, or a re-review of the same project do not count as independent multi-project recurrence. Subjective observations from a single video must stay `Candidate` and must not be promoted directly to mandatory (`Always`/`Never`) rules.

Assign `Confidence` separately (`High`, `Medium`, `Low`):
- `High`: direct, clear evidence and well-supported generalization.
- `Medium`: credible evidence with limited recurrence or scope uncertainty.
- `Low`: indirect evidence, incomplete coverage, unclear cause, or weak generalization (`Validated` is never allowed with `Low` confidence).

### 6. Prioritize and focus on 3–5 lessons

Keep each learning run focused on at most **3–5** (hard cap **5**) of the most important new or materially improved lessons; store fewer (including 0) when evidence supports fewer. Prioritize:
1. confirmed factual, safety, trust, or release-integrity safeguards;
2. high-impact, high-confidence root causes;
3. recurring weaknesses across distinct projects;
4. broadly useful practices supported by strengths;
5. lower-impact polish only when clearly reusable.

Leave project-specific fixes out of `docs/motion-graphics-principles.md` and note them in the run summary instead.

### 7. Compare against existing principles (deduplicate, update, detect conflicts)

Read all of `docs/motion-graphics-principles.md` (and check the linked detailed handbooks) before writing.

For each selected lesson:
- **Match existing principles by meaning, behavior, purpose, and conditions** — not exact wording.
- **Update existing entry if already represented:**
  - Preserve its stable ID (`MGL-001`, `MGL-002`, ...) and `First observed` date.
  - Preserve ALL prior `Evidence:` bullets; append only genuinely new evidence without duplicating the same report/finding reference.
  - Refine wording or narrow/broaden scope only when new evidence justifies it.
  - Update `Last reinforced` and recalculate `Evidence count` (`N reports / M projects`).
  - Promote `Candidate` → `Validated` only when the validation threshold is met.
  - Do not downgrade a `Validated` principle merely because a later project did not exhibit the defect.
  - If a justified reclassification changes `Type`, update the `- **Type:**` field; in polarity layout, also move the marked block to the new category section without changing its ID or historical evidence. In topical layout (`## 1. ...` – `## 9. ...`), pass `--section` (or `"section"` in JSON) only when moving or adding to a specific topic section.
- **Detect contradictions:**
  - If a candidate opposes an existing principle (`Always`/`Prefer` vs `Refrain`/`Never` on the same subject), check whether their `Applies when` conditions or `Scope` genuinely separate them.
  - If the contradiction is real, **do not silently pick one or add a duplicate/conflicting rule**. Leave `docs/motion-graphics-principles.md` unchanged for that conflict and report it for human resolution.
- **Add new entry only for genuinely new knowledge:**
  - Allocate the next unused stable ID (`MGL-NNN`), place it in the matching topic section (or remove `_No principles recorded._` in legacy polarity layout), and link `Related docs` if an existing handbook covers detailed mechanics.
  - Keep tool/repo/pipeline implementation lessons separate from pure craft/narrative principles: flag implementation-only findings for [`docs/motion-graphics-technical-reference.md`](../../../docs/motion-graphics-technical-reference.md) (`MGT-*`) rather than mixing build mechanics into `docs/motion-graphics-principles.md`.
  - Never delete existing principles automatically; flag obsolete entries for human review.

### 8. Write safely and validate

- Update only `docs/motion-graphics-principles.md` (unless explicitly asked to update `docs/motion-graphics-technical-reference.md` for a runtime/pipeline lesson).
- Preserve exact `<!-- MGL-BEGIN MGL-NNN -->` / `<!-- MGL-END MGL-NNN -->` markers and unrelated entries.
- Validate the updated file before finalizing using:
  `python3 .claude/skills/motion-graphics-learning/scripts/mgl.py validate`
  (or `mgl.py upsert [--section <topic>] --dry-run` / `upsert` for deterministic marker-safe updates).
- Do not create a separate learning log, duplicate index, or report archive unless explicitly asked.

### 9. Return a concise run summary

Report:
- `media-critic` report(s) processed and their targets;
- new entries added and existing entries updated;
- IDs and one-line summaries of the 3–5 changes made (and any status promotions);
- candidate lessons deliberately kept out because they were project-specific or weakly supported;
- detected duplicates skipped or contradictions surfaced for human resolution;
- exact path updated (`docs/motion-graphics-principles.md`) and validation check result.

## Hard constraints

- Do not modify video projects, scripts, assets, or the rendering pipeline.
- Do not re-render videos or invoke critic skills during learning.
- Do not install dependencies.
- Do not invent evidence, timestamps, source IDs, recurrence, or factual verification.
- Do not create rules from scores alone or treat unassessed dimensions as evidence.
- Do not generalize a project-specific issue into a universal rule or promote one video's subjective observation into a mandatory rule.
- Do not duplicate existing principles or update files other than `docs/motion-graphics-principles.md` unless explicitly requested.

## References

- `scripts/mgl.py` — report discovery, duplicate/contradiction checks, entry validation, and safe upsert helper.
- `references/media-critic-input-contract.md` — discovery paths, contract fields, and evidence rules.
- `references/learning-policy.md` — classification, validation thresholds, scope, and conflict policy.
- `references/principle-entry-format.md` — canonical entry structure, markers, and update rules.
- `templates/motion-graphics-principles.md` — initial canonical file structure.
- `examples/motion-graphics-principles.example.md` — illustrative example entries.
