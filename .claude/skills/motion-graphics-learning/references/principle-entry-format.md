# Canonical Principle Entry Format

`docs/motion-graphics-principles.md` is human-readable Markdown with exact HTML comment markers around every entry so agents and `scripts/mgl.py` can update single entries deterministically without disturbing unrelated rules.

## Entry template

```markdown
<!-- MGL-BEGIN MGL-001 -->
### MGL-001 — Short imperative title

- **Type:** Prefer
- **Rule:** Prefer progressive reveals when explaining a process with multiple dependent stages.
- **Applies when:** The audience needs to understand the order or causal dependency between stages.
- **Reason:** Revealing all stages at once obscures causal sequence and splits viewer attention.
- **Scope:** Context-specific
- **Status:** Candidate
- **Confidence:** Medium
- **Evidence count:** 1 report / 1 project
- **First observed:** YYYY-MM-DD
- **Last reinforced:** YYYY-MM-DD
- **Related docs:** [`docs/explanation-devices.md`](explanation-devices.md) *(optional)*
- **Evidence:**
  - `projects/<category>/<slug>/qa/media-review/media-review.json` — target `projects/<category>/<slug>/renders/portrait/final.mp4` (`fp:<short_or_full_fingerprint>`); `MC-003`; source `V-007`; video; 00:18–00:27; report observation: [brief grounded summary].

<!-- MGL-END MGL-001 -->
```

## Allowed values

- `Type`: `Always`, `Prefer`, `Refrain`, `Never` (in the legacy polarity template layout, `Type` must match the enclosing `## <Type>` heading; in topic-organized `docs/motion-graphics-principles.md`, `- **Type:**` still carries the classification inside `## <N>. <Topic>` headings).
- `Scope`: `Global`, `Format-specific`, `Context-specific`.
- `Status`: `Candidate`, `Validated`.
- `Confidence`: `High`, `Medium`, `Low`.

## ID rules

- IDs use `MGL-` plus at least three digits, starting at `MGL-001`.
- Keep existing IDs stable on routine reinforcement/upsert runs (`mgl.py upsert`); allocate `max_existing_id + 1` for new entries and check for duplicates before writing.
- `MGL-BEGIN` and `MGL-END` markers must match the heading ID exactly.

## Updating an existing entry

When updating:
- preserve the ID and `First observed` date;
- preserve all prior `Evidence:` items untouched (whether written as compact inline `- **Evidence:** ...` citations or indented `  - ...` sub-bullets);
- append new evidence only when that `(report_path, MC-ID/fingerprint)` pair is not already cited;
- update `Last reinforced` date;
- update `Evidence count` to reflect distinct `(report_path, fingerprint)` reviews/sources and distinct projects (not raw finding count);
- refine `Rule`, `Applies when`, `Scope`, `Status`, or `Confidence` only when new evidence justifies it;
- in legacy polarity layout, if `Type` changes, move the marked block to the matching section and restore `_No principles recorded._` if the previous section becomes empty. In topic-organized layout, update `- **Type:**` in place unless moving between topic sections via `--section`.

Never copy a project-specific symptom verbatim as a rule; distill the reusable root cause and keep the concrete observation inside `Evidence`.
