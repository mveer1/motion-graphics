# Motion Graphics Principles

Single source of truth for reusable Motion Lab production principles learned from consolidated `media-critic` reviews (`projects/**/qa/media-review/media-review.json`). Maintained exclusively by the [`motion-graphics-learning`](../.claude/skills/motion-graphics-learning/SKILL.md) skill.

Production agents should consult the rules below alongside phase playbooks and pinned style templates. Keep detailed techniques, parameters, examples, and historical notes in their specialized handbooks (linked at the bottom) rather than duplicating them here.

## Entry Contract

Every entry uses stable markers (`<!-- MGL-BEGIN MGL-NNN -->` / `<!-- MGL-END MGL-NNN -->`) and contains:

- **Type:** `Always` | `Prefer` | `Refrain` | `Never`
- **Rule:** Concise, actionable guidance
- **Applies when:** Explicit condition or trigger
- **Reason:** Underlying root cause or mechanism
- **Scope:** `Global` | `Format-specific` | `Context-specific`
- **Status:** `Candidate` | `Validated`
- **Confidence:** `High` | `Medium` | `Low`
- **Evidence count:** Distinct reports / distinct projects
- **First observed** / **Last reinforced:** `YYYY-MM-DD`
- **Evidence:** Report path, target project/slug, `MC-...` finding ID, source specialist finding ID, domain, timestamp/scene, and grounded observation
- **Related docs** *(optional)*: Links to detailed handbooks or specs when relevant

---

## Always

Mandatory practices required whenever their stated condition applies.

_No principles recorded._

## Prefer

Recommended approaches in defined situations.

_No principles recorded._

## Refrain

Patterns to avoid unless explicitly justified.

_No principles recorded._

## Never

Non-negotiable correctness, safety, or integrity constraints (not style preferences).

_No principles recorded._

---

## Detailed Reference Handbooks (Preserved Separately)

Detailed specifications, examples, experimental craft rules, and historical project retros stay in their dedicated documents. Future learned principles should link to these rather than duplicating them:

| Document | Owns | Status note |
|---|---|---|
| [`docs/shot-grammar.md`](shot-grammar.md) | Composition archetypes, shot sizes, `Studio.space.shot` camera moves, transitions, direction checks | Techniques marked `experimental` pending render-host verification |
| [`docs/explanation-devices.md`](explanation-devices.md) | Narrator-job to runtime-device lookup (`Studio.comp.*`), per-film caps, narration bans | Marked `experimental`; unverified on full M2 renders |
| [`docs/personality-and-hooks.md`](personality-and-hooks.md) | Narrative personalities, 3-direction hook process, visual hooks, endings | Spec-backed handbook (`specs/personalities.json`, `specs/hook-formulas.json`) |
| [`docs/short-form-lessons.md`](short-form-lessons.md) | Adopted short-form & HyperFrames craft lessons, pre-critic Nov 2026 measurements, limits | Contains historical adoption notes & uncalibrated thresholds |
| [`docs/social-media-skills-lessons.md`](social-media-skills-lessons.md) | Adopted packaging, hook/cut tests, analytics & open experiments | Unrendered/uncalibrated rules evaluated via future reviews |
| [`docs/style-templates.md`](style-templates.md) | Visual-job templates (`systems-blueprint`, `storybook`, etc.), pacing budgets, template refinement loop | Template versions carry their own revision logs |
| [`docs/caption-design.md`](caption-design.md) | Word-timed caption presets, lanes, text floors, contrast | Linked from `specs/caption-presets.json` |
| [`docs/reference-playbook.md`](reference-playbook.md) | Measured techniques & precedent moments from external reference videos | Generated from `catalogue/data/references/` |
| [`.claude/skills/story-writer/references/lessons.md`](../.claude/skills/story-writer/references/lessons.md) | Story-writer retro log (`L1–L17`) and open story experiments | Phase-2 narrative/pacing retro archive |
