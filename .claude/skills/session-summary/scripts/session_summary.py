#!/usr/bin/env python3
"""
.claude/skills/session-summary/scripts/session_summary.py

Stdlib helper to initialize, scaffold, and validate `docs/sessions/INDEX.md`
and per-session summary files under `docs/sessions/`.

Usage:
    python3 .claude/skills/session-summary/scripts/session_summary.py init
    python3 .claude/skills/session-summary/scripts/session_summary.py scaffold \
        --date 2026-12-04 --slug example-work --title "Example Work" \
        --topics "Topic A, Topic B"
    python3 .claude/skills/session-summary/scripts/session_summary.py validate [--strict]
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Dict, List, Tuple

REPO_ROOT = Path(__file__).resolve().parents[4]
SESSIONS_DIR = REPO_ROOT / "docs" / "sessions"
INDEX_PATH = SESSIONS_DIR / "INDEX.md"

REQUIRED_HEADINGS = (
    "Topics Covered",
    "Shortcomings",
    "Learnings",
    "Alternate Approaches",
)

INDEX_HEADER = """# Session Summaries Index

Retrospective summaries of completed work sessions (newest first). For active cross-host operational resume state, see `prompts/state/` (`session-handoff`). For learned media-critic production rules, see `docs/motion-graphics-principles.md` (`motion-graphics-learning`).

| Date | Session Name | Topics | Summary |
|---|---|---|---|
"""

SESSION_TEMPLATE = """# {title}

- **Date:** {date}
- **Branch / Commits:** `{branch}`
- **Host / Environment:** `{host}`
- **Status:** `{status}`

## Topics Covered

- TODO: Describe topics covered, decisions made, and key files modified.

## Shortcomings

- TODO: List unverified paths, remaining gaps, failing checks, or compromises.

## Learnings

- TODO: Record root causes, verified constraints, and measured observations.

## Alternate Approaches

- TODO: Document alternatives considered, trade-offs, and when to revisit them.
"""

SECRET_PATTERNS = (
    r"bearer\s+[a-z0-9\-._~+/]+=*",
    r"\bghp_[a-zA-Z0-9]{20,}",
    r"\bsk-[a-zA-Z0-9]{20,}",
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
)

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
LINK_RE = re.compile(r"^\[([^\]]+)\]\(([^)]+)\)$")


def ensure_index(sessions_dir: Path = SESSIONS_DIR) -> Path:
    """Create `docs/sessions/INDEX.md` if it does not already exist."""
    sessions_dir.mkdir(parents=True, exist_ok=True)
    index_path = sessions_dir / "INDEX.md"
    if not index_path.exists():
        index_path.write_text(INDEX_HEADER, encoding="utf-8")
    return index_path


def _split_table_row(line: str) -> List[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def _parse_index_rows(index_text: str) -> Tuple[int, List[Dict[str, str]]]:
    """Return (separator_line_index, parsed_rows) from `INDEX.md`."""
    lines = index_text.splitlines()
    sep_idx = -1
    rows: List[Dict[str, str]] = []
    for idx, line in enumerate(lines):
        if re.match(r"^\|\s*---+\s*\|", line.strip()):
            sep_idx = idx
            continue
        if sep_idx != -1:
            if not line.strip():
                continue
            if not line.strip().startswith("|"):
                break
            cells = _split_table_row(line)
            if len(cells) < 4:
                rows.append({"line": str(idx + 1), "raw": line, "malformed": "true"})
                continue
            rows.append({
                "line": str(idx + 1),
                "date": cells[0],
                "name": cells[1],
                "topics": cells[2],
                "summary": cells[3],
            })
    return sep_idx, rows


def _escape_cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ").strip()


def scaffold_session(
    *,
    date: str,
    slug: str,
    title: str,
    topics: str,
    branch: str = "TBD",
    host: str = "TBD",
    status: str = "completed",
    sessions_dir: Path = SESSIONS_DIR,
    force: bool = False,
) -> Path:
    """Create a session summary file and prepend its row to `INDEX.md`."""
    if not DATE_RE.match(date):
        raise ValueError(f"Invalid --date {date!r}; expected YYYY-MM-DD.")
    if not SLUG_RE.match(slug):
        raise ValueError(f"Invalid --slug {slug!r}; expected kebab-case [a-z0-9-].")

    index_path = ensure_index(sessions_dir)
    filename = f"{date}-{slug}.md"
    target = sessions_dir / filename
    if target.exists() and not force:
        raise FileExistsError(
            f"{target} already exists. Choose a distinct slug (e.g. 02-{slug}) or pass --force."
        )

    content = SESSION_TEMPLATE.format(
        title=title.strip(),
        date=date,
        branch=branch.strip(),
        host=host.strip(),
        status=status.strip(),
    )
    target.write_text(content, encoding="utf-8")

    index_text = index_path.read_text(encoding="utf-8")
    sep_idx, existing_rows = _parse_index_rows(index_text)
    if sep_idx == -1:
        raise ValueError(f"Could not find Markdown table separator in {index_path}.")

    rel_pointer = f"./{filename}"
    already_linked = any(
        (m := LINK_RE.match(r.get("summary", ""))) and m.group(2).lstrip("./") == filename
        for r in existing_rows
    )
    if not already_linked:
        new_row = (
            f"| {_escape_cell(date)} | {_escape_cell(title)} | "
            f"{_escape_cell(topics)} | [{filename}]({rel_pointer}) |"
        )
        lines = index_text.splitlines()
        lines.insert(sep_idx + 1, new_row)
        index_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    return target


def _extract_sections(md_text: str) -> Dict[str, str]:
    sections: Dict[str, List[str]] = {}
    current: str | None = None
    for line in md_text.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            current = m.group(1).strip()
            sections.setdefault(current, [])
        elif current is not None:
            sections[current].append(line)
    return {k: "\n".join(v).strip() for k, v in sections.items()}


def validate_sessions(
    sessions_dir: Path = SESSIONS_DIR,
    *,
    strict: bool = False,
) -> Tuple[bool, Dict[str, object]]:
    """Validate `INDEX.md`, pointer targets, required headings, orphans, and secret patterns."""
    errors: List[str] = []
    warnings: List[str] = []

    index_path = sessions_dir / "INDEX.md"
    if not index_path.exists():
        errors.append(f"Missing index file: {index_path}")
        return False, {"ok": False, "errors": errors, "warnings": warnings, "sessions": 0}

    index_text = index_path.read_text(encoding="utf-8")
    sep_idx, rows = _parse_index_rows(index_text)
    if sep_idx == -1:
        errors.append("INDEX.md is missing the Markdown table header/separator.")

    referenced_files: set[Path] = set()
    seen_targets: set[str] = set()
    sessions_resolved = sessions_dir.resolve()

    for row in rows:
        ln = row["line"]
        if row.get("malformed"):
            errors.append(f"INDEX.md line {ln}: expected 4 pipe-delimited columns.")
            continue
        if not DATE_RE.match(row["date"]):
            errors.append(f"INDEX.md line {ln}: invalid date {row['date']!r} (expected YYYY-MM-DD).")
        if not row["name"]:
            errors.append(f"INDEX.md line {ln}: empty session name.")
        if not row["topics"]:
            warnings.append(f"INDEX.md line {ln}: empty topics cell.")
        m = LINK_RE.match(row["summary"])
        if not m:
            errors.append(f"INDEX.md line {ln}: summary cell {row['summary']!r} must be a Markdown link [label](path).")
            continue

        raw_target = m.group(2).split("#", 1)[0]
        target_path = (sessions_dir / raw_target).resolve()
        try:
            target_path.relative_to(sessions_resolved)
        except ValueError:
            errors.append(f"INDEX.md line {ln}: pointer {raw_target!r} escapes {sessions_dir}.")
            continue

        norm_key = str(target_path)
        if norm_key in seen_targets:
            errors.append(f"INDEX.md line {ln}: duplicate pointer to {raw_target!r}.")
        seen_targets.add(norm_key)

        if not target_path.exists():
            errors.append(f"INDEX.md line {ln}: target file does not exist: {raw_target}")
            continue
        referenced_files.add(target_path)

    disk_files = {
        p.resolve()
        for p in sessions_dir.glob("*.md")
        if p.name != "INDEX.md"
    }
    for orphan in sorted(disk_files - referenced_files):
        errors.append(f"Orphan session summary missing from INDEX.md: {orphan.name}")

    for path in sorted(referenced_files | disk_files):
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        sections = _extract_sections(text)
        for heading in REQUIRED_HEADINGS:
            if heading not in sections:
                errors.append(f"{path.name}: missing required heading '## {heading}'.")
            elif not sections[heading]:
                errors.append(f"{path.name}: section '## {heading}' is empty.")
            elif "TODO:" in sections[heading]:
                msg = f"{path.name}: section '## {heading}' still contains a TODO placeholder."
                (errors if strict else warnings).append(msg)

        for pat in SECRET_PATTERNS:
            if re.search(pat, text, flags=re.IGNORECASE):
                errors.append(f"{path.name}: potential secret pattern matched ({pat}).")

    if strict and warnings:
        errors.extend(f"[strict] {w}" for w in warnings)

    ok = len(errors) == 0
    return ok, {
        "ok": ok,
        "sessions": len(referenced_files),
        "errors": errors,
        "warnings": warnings,
    }


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Manage and validate docs/sessions/ summaries.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init", help="Ensure docs/sessions/INDEX.md exists.")

    sp = sub.add_parser("scaffold", help="Create a session summary file and prepend it to INDEX.md.")
    sp.add_argument("--date", required=True, help="Session date (YYYY-MM-DD)")
    sp.add_argument("--slug", required=True, help="Kebab-case session slug")
    sp.add_argument("--title", required=True, help="Human-readable session name")
    sp.add_argument("--topics", required=True, help="Short comma-separated topic summary for INDEX.md")
    sp.add_argument("--branch", default="TBD", help="Branch / commit reference")
    sp.add_argument("--host", default="TBD", help="Host / environment label")
    sp.add_argument("--status", default="completed", choices=["completed", "partial"])
    sp.add_argument("--force", action="store_true", help="Overwrite target file if it exists")

    vp = sub.add_parser("validate", help="Validate INDEX.md links, headings, orphans, and secrets.")
    vp.add_argument("--strict", action="store_true", help="Treat warnings and TODO placeholders as errors.")
    vp.add_argument("--json", action="store_true", help="Print JSON output.")

    args = parser.parse_args(argv)
    if args.cmd == "init":
        p = ensure_index()
        print(f"Initialized {p.relative_to(REPO_ROOT)}")
        return 0
    if args.cmd == "scaffold":
        p = scaffold_session(
            date=args.date,
            slug=args.slug,
            title=args.title,
            topics=args.topics,
            branch=args.branch,
            host=args.host,
            status=args.status,
            force=args.force,
        )
        print(f"Scaffolded {p.relative_to(REPO_ROOT)} and updated {INDEX_PATH.relative_to(REPO_ROOT)}")
        return 0
    if args.cmd == "validate":
        ok, report = validate_sessions(strict=args.strict)
        if args.json:
            print(json.dumps(report, indent=2))
        else:
            for w in report["warnings"]:
                print(f"[WARN] {w}")
            for e in report["errors"]:
                print(f"[FAIL] {e}")
            if ok:
                print(f"[PASS] {report['sessions']} session summary(ies) validated cleanly.")
        return 0 if ok else 1
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
