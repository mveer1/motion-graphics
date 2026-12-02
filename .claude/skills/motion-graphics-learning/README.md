# motion-graphics-learning

A small learning skill that converts consolidated `media-critic` reports into reusable Motion Lab production principles in [`docs/motion-graphics-principles.md`](../../../docs/motion-graphics-principles.md).

## Install & location

Lives at `.claude/skills/motion-graphics-learning/` and uses only Python 3 standard library modules for its optional CLI helper (`scripts/mgl.py`).

## Run

Invoke `motion-graphics-learning` with an explicit report path or ask it to discover reports in the repository's review-output folders. Examples:

> Learn from `projects/history/noahs-ark/qa/media-review/media-review.json` and update `docs/motion-graphics-principles.md`.

> Discover consolidated `media-critic` reports under `projects/**/qa/media-review/` and summarize candidates before updating principles.

## Canonical principles destination

```text
docs/motion-graphics-principles.md
```

This is the single source of truth for learned craft, narrative, and quality principles (`MGL-*`), grouped by topic (`## 1.` – `## 9.`, each entry classified via `- **Type:** Always | Prefer | Refrain | Never`). Repository, runtime, and pipeline operational details live in [`docs/motion-graphics-technical-reference.md`](../../../docs/motion-graphics-technical-reference.md) (`MGT-*`), and detailed domain techniques remain in their dedicated `docs/` handbooks linked via `Related docs`.

## Report discovery

`media-critic` saves consolidated reports at:

```text
projects/<category>/<slug>/qa/media-review/media-review.json
```

(and versioned `projects/<category>/<slug>/<version>/qa/media-review/media-review.json`, with `media-review.md` as prose fallback only if JSON is missing). Discovery ignores unrelated QA JSONs (`creative-review.json`, `story-review.json`, `fitness-review.json`, `motion-qa.json`, `frame-review/report.json`) and specialist files (`video-review.json`, `audio-review.json`, `narration-review.json`).

Run the deterministic helper to inspect candidate reports or validate the principles file:

```bash
python3 .claude/skills/motion-graphics-learning/scripts/mgl.py discover
python3 .claude/skills/motion-graphics-learning/scripts/mgl.py validate
```

## Rule types & safeguards

- **Always** — mandatory practice whenever its stated condition applies.
- **Prefer** — recommended approach in specific situations.
- **Refrain** — pattern to avoid unless justified.
- **Never** — non-negotiable correctness, safety, or integrity constraint (not style taste).

Safeguards:
- Focus each run on the 3–5 most important new or materially improved lessons (hard max 5).
- Subjective lessons from one project remain `Candidate`; `Validated` requires recurrence across 2+ distinct projects or an objective correctness/integrity safeguard.
- Scores alone never create rules; unassessed domains are never treated as evidence.
- Updating an entry preserves ID, `First observed`, and all historical `Evidence` bullets.
- Duplicate rules and opposing contradictions are detected and surfaced before writing.
