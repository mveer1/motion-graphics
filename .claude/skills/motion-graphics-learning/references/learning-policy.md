# Learning Policy

## The four types

| Type | Store when | Do not use for |
|---|---|---|
| Always | A mandatory practice or verifiable safeguard must run whenever its condition applies. | Subjective aesthetic taste. |
| Prefer | A recommended approach improves outcomes under stated conditions. | Universal mandates based on one video. |
| Refrain | A pattern harms clarity or craft in a defined context, unless explicitly justified. | Blanket bans across unrelated genres. |
| Never | A non-negotiable correctness, safety, trust, or integrity constraint is objectively supported. | Style preferences, taste, or single-video subjective criticism. |

`Applies when` is mandatory for all four types. Conditions keep rules actionable rather than dogmatic.

## Scope

- `Global`: evidence supports broad reuse across Motion Lab projects.
- `Format-specific`: evidence supports a defined form/format (e.g., portrait short-form explainers, landscape long-form documentaries).
- `Context-specific`: evidence supports a specific creative, narrative, or technical condition.

Choose the narrowest justified scope. Do not generalize a project-specific fix into a universal rule.

## Status thresholds

### Candidate

Use `Candidate` when:
- a subjective or craft lesson comes from one project;
- the underlying root cause is plausible but not yet corroborated;
- review coverage is partial or evidence is indirect;
- a strength looks promising but has only one supporting project.

### Validated

Use `Validated` when:
- substantially the same underlying issue or effective practice recurs in **at least two distinct projects** with independent evidence; or
- an objective, independently verifiable correctness, safety, or integrity failure clearly justifies a general safeguard (`Always` or `Never`, `High` confidence).

Repeated findings from the same scene, same underlying event, or multiple reviews of the same project do not count as independent recurrence.

Status and confidence are separate (`High`, `Medium`, `Low`). A single-project lesson may have `High` confidence on that video while remaining `Candidate`. A `Validated` rule may never carry `Low` confidence.

## Evidence priority & per-run limit

Prioritize lessons by:
1. audience harm, factual correctness, safety, trust, and release integrity;
2. underlying root causes behind recurring or high-impact findings;
3. cross-project recurrence;
4. confidence in the causal explanation;
5. broadly reusable practices from evidenced strengths.

Never turn scores alone or every critic recommendation into a rule. Keep each run focused on the **3–5 most important** new or materially improved lessons (hard max **5**; 0 is valid when nothing generalizes). Mention project-specific fixes only in the run summary.

## Upsert, duplicate, and conflict policy

- Match by meaning, behavior, purpose, and conditions — not exact phrasing.
- Also check `docs/motion-graphics-technical-reference.md` and `docs/` detailed handbooks linked at the bottom of `docs/motion-graphics-principles.md`; reference handbooks via `Related docs` instead of duplicating detailed recipes, build/runtime workarounds, or specs.
- If a matching principle exists, update it: preserve its ID, `First observed`, and all historical `Evidence` lines; append only non-duplicate evidence; update `Last reinforced`, `Evidence count`, and status/scope only when justified.
- Check for opposing-polarity contradictions (`Always`/`Prefer` vs `Refrain`/`Never`) on overlapping subjects and conditions. If conditions do not cleanly separate them, **do not silently pick one or write a conflicting duplicate** — surface the conflict for human resolution.
- Never delete existing principles automatically; flag obsolete rules for review.
