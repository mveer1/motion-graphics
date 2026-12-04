---
name: session-summary
description: >-
  Generate and commit retrospective engineering and production session summaries
  under docs/sessions/ with a maintained INDEX.md pointer table. Use at the end
  of a work session or whenever the user asks to "summarize this session",
  "write a session summary", "wrap up the session", or "log session learnings,
  shortcomings, and alternate approaches".
version: 1.0.0
---

# Session Summary

Create durable, git-committed retrospective summaries of completed work sessions in `docs/sessions/`, indexed in [`docs/sessions/INDEX.md`](../../../docs/sessions/INDEX.md).

## Scope & Boundaries

- **`session-summary` (this skill):** Committed retrospective records in `docs/sessions/` covering **Topics Covered**, **Shortcomings**, **Learnings**, and **Alternate Approaches**.
- **`session-handoff`:** Ephemeral, gitignored (`prompts/state/`) operational resume checklists, render queues, and decision packs for mid-flight cross-host handoffs. Do not duplicate live queues here.
- **`motion-graphics-learning`:** Distills consolidated `media-critic` QA reports into `MGL-*` rules in `docs/motion-graphics-principles.md`. Cross-reference it when a session surfaces a reusable media craft rule, rather than replacing it.

## Workflow

### 1. Gather Ground Truth (Honesty First)

Inspect what actually happened in the repository and session before writing:

```bash
git --no-pager status --short
git --no-pager branch --show-current
git --no-pager log -n 8 --oneline
git --no-pager diff --stat
```

- Ground all claims in inspected files, actual diffs, and observed command/test outputs from the session.
- Never claim tests passed, renders succeeded, or hosts worked unless actually observed in this session; log unverified platforms or deferred checks explicitly under **Shortcomings**.
- Check `docs/sessions/INDEX.md` (if present) so the new slug does not collide with an earlier summary from the same date.

### 2. Choose Slug & File Path

- Store each session in its own file under `docs/sessions/`:
  - First session of the day: `docs/sessions/YYYY-MM-DD-<kebab-slug>.md`
  - Subsequent sessions on the same date: `docs/sessions/YYYY-MM-DD-02-<kebab-slug>.md` (or distinct descriptive slug).
- Optionally scaffold the file and index row using the stdlib helper:

```bash
python3 .claude/skills/session-summary/scripts/session_summary.py scaffold \
  --date YYYY-MM-DD \
  --slug <kebab-slug> \
  --title "<Human-Readable Session Name>" \
  --topics "<Concise topics>" \
  --branch "$(git branch --show-current)" \
  --host "<host-profile-or-os>"
```

### 3. Author the Summary & Update `INDEX.md`

Follow [`references/summary-template.md`](./references/summary-template.md). Every summary must include:

1. **Header & Metadata** (`Date`, `Branch / Commits`, `Host / Environment`, `Status`).
2. **`## Topics Covered`** — Objectives, design choices, subsystems changed, and deliverables (concise thematic bullets, not a raw line dump).
3. **`## Shortcomings`** — Unverified hosts/tests, known failures, deferred work, compromises, or technical debt.
4. **`## Learnings`** — Root causes, verified constraints, tool quirks, and measured timings/memory/test counts. Note any candidate promotion to `docs/motion-graphics-technical-reference.md` (`MGT-*`), `docs/motion-graphics-principles.md` (`MGL-*`), or `TODO.md`.
5. **`## Alternate Approaches`** — Viable alternatives considered (or clear in hindsight), trade-offs accepted, why the chosen path won, and what would trigger revisiting an alternate.

Rules:
- **Zero Secrets:** Never write API keys, tokens, bearer strings, private keys, or credentials into summaries.
- **Keep `INDEX.md` newest-first:** Place the latest session row immediately below the table separator with a relative Markdown pointer (`[YYYY-MM-DD-<slug>.md](./YYYY-MM-DD-<slug>.md)`).

### 4. Validate Before Committing

```bash
python3 .claude/skills/session-summary/scripts/session_summary.py validate --strict
```

Confirm:
- Every row in `docs/sessions/INDEX.md` resolves to an existing file in `docs/sessions/`.
- No orphan `.md` files exist in `docs/sessions/` without an index entry.
- All four required headings exist and contain no `TODO:` placeholders.

### 5. Commit After Session Completion

Inspect `git status` carefully before staging — working trees in Motion Lab may contain personal or half-finished files outside the completed session scope. Never run `git add -A` blindly, and never push unless the user asks.

- **Pattern A (Recommended when work and summary are separated):** Commit the session's code/doc changes first, record the commit reference if helpful, then stage `docs/sessions/` and commit:
  ```bash
  git add docs/sessions/INDEX.md docs/sessions/YYYY-MM-DD-<slug>.md
  git commit -m "docs(sessions): add YYYY-MM-DD <slug> summary"
  ```
- **Pattern B (Combined session wrap-up commit):** Stage the verified session deliverables together with `docs/sessions/INDEX.md` and `docs/sessions/YYYY-MM-DD-<slug>.md` in one explicitly scoped commit.

## References

- [`references/summary-template.md`](./references/summary-template.md) — Canonical `INDEX.md` table and summary file template.
- [`scripts/session_summary.py`](./scripts/session_summary.py) — Stdlib initializer, scaffolder, and strict validator.
