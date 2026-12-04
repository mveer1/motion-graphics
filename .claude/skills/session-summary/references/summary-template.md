# Session Summary Templates

Use these canonical structures when creating or updating `docs/sessions/`.

---

## 1. Index Entry (`docs/sessions/INDEX.md`)

Insert new sessions at the **top** of the table (newest first) right below the header separator row:

```markdown
# Session Summaries Index

Retrospective summaries of completed work sessions (newest first). For active cross-host operational resume state, see `prompts/state/` (`session-handoff`). For learned media-critic production rules, see `docs/motion-graphics-principles.md` (`motion-graphics-learning`).

| Date | Session Name | Topics | Summary |
|---|---|---|---|
| YYYY-MM-DD | <Session Name> | <Concise comma-separated topics> | [YYYY-MM-DD-<slug>.md](./YYYY-MM-DD-<slug>.md) |
```

---

## 2. Session Summary File (`docs/sessions/YYYY-MM-DD-<slug>.md`)

```markdown
# <Session Name>

- **Date:** YYYY-MM-DD
- **Branch / Commits:** `<branch>` (`<base-or-commit-ref>`)
- **Host / Environment:** `<e.g. apple-silicon-16gb | apple-silicon-8gb | windows>`
- **Status:** `completed`

## Topics Covered

Summarize the main objectives, design decisions, subsystems modified, and deliverables produced. Group by theme rather than pasting a raw `git diff --stat`. Cite concrete files/symbols verified during the session.

## Shortcomings

List honest gaps and limits observed in this session:
- Checks, platforms, or hosts **not** verified yet (e.g., tested on 16 GB Mac only, not yet re-run on 8 GB Mac or Windows).
- Failing tests, pre-existing failures observed, compromises, or deferred edge cases.
- Any follow-up cleanup still needed.

## Learnings

Record concrete facts, measured numbers, root causes, and constraints verified during the session:
- **Verified mechanics / root causes:** What actually caused an issue or made the design work.
- **Measured observations:** Actual wall times, memory footprints, test counts, or tool behavior.
- **Graduations (optional):** Note if any finding belongs in `docs/motion-graphics-technical-reference.md` (`MGT-*`), `docs/motion-graphics-principles.md` (`MGL-*`), or `TODO.md`.

## Alternate Approaches

Document the main alternative paths considered (or clear alternatives in hindsight), why the chosen approach won, and when an alternate would be worth revisiting.
```
