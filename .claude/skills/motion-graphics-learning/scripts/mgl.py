#!/usr/bin/env python3
"""
Helper CLI for the motion-graphics-learning skill.

Provides deterministic, stdlib-only tooling for:
1. Discovering consolidated media-critic reports (projects/**/qa/media-review/media-review.json)
   while strictly filtering out unrelated QA JSONs and specialist reports.
2. Tracking already-cited reports in docs/motion-graphics-principles.md to prevent double processing.
3. Validating principle entries, Candidate/Validated thresholds, duplicate evidence,
   duplicate rules, and opposing-polarity contradictions.
4. Safely upserting candidate/validated entries in dry-run or atomic write mode.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

REPO_ROOT = Path(__file__).resolve().parents[4]
DEFAULT_PRINCIPLES = REPO_ROOT / "docs" / "motion-graphics-principles.md"

SECTIONS = ("Always", "Prefer", "Refrain", "Never")
EMPTY_PLACEHOLDER = "_No principles recorded._"
META_SECTION_PREFIXES = (
    "index",
    "maintenance contract",
    "entry contract",
    "detailed handbooks",
    "detailed reference handbooks",
)
ALLOWED_SCOPES = {"Global", "Format-specific", "Context-specific"}
ALLOWED_STATUSES = {"Candidate", "Validated"}
ALLOWED_CONFIDENCES = {"High", "Medium", "Low"}

REQUIRED_MEDIA_REVIEW_KEYS = {
    "critic",
    "status",
    "target",
    "verdict",
    "domain_summaries",
    "findings",
    "strengths",
    "specialist_integrity",
    "coverage",
    "not_assessed",
    "action_sequence",
}

POSITIVE_TYPES = {"Always", "Prefer"}
NEGATIVE_TYPES = {"Refrain", "Never"}

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "before", "between", "by", "can",
    "do", "each", "every", "for", "from", "if", "in", "into", "is", "it", "its",
    "never", "no", "not", "of", "on", "only", "or", "other", "should", "such",
    "than", "that", "the", "their", "them", "then", "there", "these", "they",
    "this", "to", "under", "unless", "until", "use", "using", "when", "where",
    "which", "while", "with", "within", "without", "always", "prefer", "refrain",
    "avoid", "keep", "make", "ensure", "must",
}


def _repo_rel(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def _normalize_token(tok: str) -> str:
    for suffix in ("ings", "ing", "ies", "ied", "ed", "es", "s"):
        if len(tok) > len(suffix) + 3 and tok.endswith(suffix):
            if suffix == "ies":
                return tok[:-3] + "y"
            if suffix == "ied":
                return tok[:-3] + "y"
            return tok[: -len(suffix)]
    return tok


def _tokenize(text: str) -> Set[str]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {_normalize_token(w) for w in words if len(w) > 2 and w not in STOPWORDS}


def _jaccard(a: Set[str], b: Set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def _overlap_coeff(a: Set[str], b: Set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / min(len(a), len(b))


def is_consolidated_media_review(data: Any) -> Tuple[bool, str]:
    """Verify a parsed JSON object conforms to the consolidated media-critic report contract."""
    if not isinstance(data, dict):
        return False, "JSON root is not an object"
    if data.get("critic") != "media-critic":
        return False, f"critic is {data.get('critic')!r}, expected 'media-critic'"
    missing = sorted(REQUIRED_MEDIA_REVIEW_KEYS - set(data.keys()))
    if missing:
        return False, f"missing required keys: {', '.join(missing)}"
    if data.get("status") not in {"complete", "partial", "blocked"}:
        return False, f"invalid status {data.get('status')!r}"
    if not isinstance(data.get("target"), dict) or not data["target"].get("path_or_slug"):
        return False, "target.path_or_slug is missing"
    if not isinstance(data.get("findings"), list) or not isinstance(data.get("strengths"), list):
        return False, "findings or strengths is not an array"
    return True, "ok"


def _project_key_from_report_path(rel_path: str) -> str:
    parts = Path(rel_path).parts
    if "qa" in parts:
        idx = parts.index("qa")
        if idx > 0:
            return "/".join(parts[:idx])
    return Path(rel_path).parent.as_posix()


def _parse_evidence_line(line: str, inline: bool = False) -> Dict[str, Any]:
    report_path = None
    all_report_paths: List[str] = []
    target = None
    mc_id = None
    fingerprint = None

    for m_src in re.finditer(r"`([^`]+?\.(?:json|md))`", line):
        src = m_src.group(1).strip()
        if src not in all_report_paths:
            all_report_paths.append(src)

    m_report = re.match(r"^\s*(?:-\s+)?`?([^\s`,;]+?\.(?:json|md))`?(?:\s|[,;]|$)", line)
    if m_report:
        report_path = m_report.group(1).strip()
    elif all_report_paths:
        report_path = all_report_paths[0]

    m_target = re.search(r"target\s+`([^`]+)`", line)
    if m_target:
        target = m_target.group(1).strip()

    m_mc = re.search(r"`(MC-\d{3,})`", line)
    if m_mc:
        mc_id = m_mc.group(1)

    m_fp = re.search(r"(?:fp:|fingerprint\s+)`?([a-f0-9]{8,64})`?", line, re.IGNORECASE)
    if m_fp:
        fingerprint = m_fp.group(1)

    project_key = target or (_project_key_from_report_path(report_path) if report_path else None)
    if project_key and project_key.startswith("projects/"):
        p_parts = Path(project_key).parts
        if "renders" in p_parts:
            project_key = "/".join(p_parts[: p_parts.index("renders")])
        elif "qa" in p_parts:
            project_key = "/".join(p_parts[: p_parts.index("qa")])

    return {
        "raw": line.strip(),
        "report_path": report_path,
        "all_report_paths": all_report_paths or ([report_path] if report_path else []),
        "target": target,
        "project_key": project_key,
        "mc_id": mc_id,
        "fingerprint": fingerprint,
        "inline": inline,
    }


def _is_meta_section(heading: str) -> bool:
    norm = re.sub(r"^\d+\.\s*", "", heading.strip()).lower()
    return any(norm.startswith(prefix) for prefix in META_SECTION_PREFIXES)


def parse_principles(text: str) -> Dict[str, Any]:
    """Parse docs/motion-graphics-principles.md into structured sections, entries, and errors.

    Supports both topic-organized headings (e.g. '## 1. Hooks and narrative entry')
    and legacy polarity headings ('## Always', '## Prefer', '## Refrain', '## Never').
    """
    lines = text.splitlines()
    raw_headings: List[Tuple[str, int]] = []
    errors: List[str] = []

    for idx, line in enumerate(lines):
        m_pol = re.match(r"^##\s+(Always|Prefer|Refrain|Never)\s*$", line)
        if m_pol:
            raw_headings.append((m_pol.group(1), idx))
        else:
            m_any = re.match(r"^##\s+(.+?)\s*$", line)
            if m_any:
                raw_headings.append((m_any.group(1).strip(), idx))

    polarity_headings = [name for name, _ in raw_headings if name in SECTIONS]
    topic_headings = [
        name for name, _ in raw_headings
        if name not in SECTIONS and not _is_meta_section(name)
    ]

    if polarity_headings:
        layout = "polarity"
        for sec in SECTIONS:
            if sec not in polarity_headings:
                errors.append(f"Missing required section heading: ## {sec}")
        valid_section_names = set(SECTIONS)
    elif topic_headings:
        layout = "topical"
        valid_section_names = set(topic_headings)
    else:
        layout = "polarity"
        for sec in SECTIONS:
            errors.append(f"Missing required section heading: ## {sec}")
        valid_section_names = set(SECTIONS)

    sections: Dict[str, Dict[str, Any]] = {}
    all_entries: List[Dict[str, Any]] = []

    for s_idx, (sec_name, start_line) in enumerate(raw_headings):
        end_line = raw_headings[s_idx + 1][1] if s_idx + 1 < len(raw_headings) else len(lines)
        if sec_name not in valid_section_names:
            for line in lines[start_line + 1 : end_line]:
                if re.match(r"^<!--\s*MGL-(?:BEGIN|END)\s+", line.strip()):
                    errors.append(
                        f"Principle marker found outside valid category sections ({sec_name}): {line.strip()}"
                    )
            continue

        body_lines = lines[start_line + 1 : end_line]
        body_text = "\n".join(body_lines)
        has_placeholder = EMPTY_PLACEHOLDER in body_lines

        entries: List[Dict[str, Any]] = []
        i = 0
        while i < len(body_lines):
            m_begin = re.match(r"^<!--\s*MGL-BEGIN\s+(MGL-\d{3,})\s*-->$", body_lines[i].strip())
            if not m_begin:
                if "MGL-END" in body_lines[i]:
                    errors.append(f"Orphan MGL-END marker in section {sec_name}: {body_lines[i].strip()}")
                i += 1
                continue

            entry_id = m_begin.group(1)
            j = i + 1
            end_marker_idx = None
            while j < len(body_lines):
                m_end = re.match(r"^<!--\s*MGL-END\s+(MGL-\d{3,})\s*-->$", body_lines[j].strip())
                if m_end:
                    if m_end.group(1) != entry_id:
                        errors.append(
                            f"Mismatched marker pair: MGL-BEGIN {entry_id} closed by MGL-END {m_end.group(1)}"
                        )
                    end_marker_idx = j
                    break
                if re.match(r"^<!--\s*MGL-BEGIN\s+", body_lines[j].strip()):
                    errors.append(f"Unclosed MGL-BEGIN {entry_id} before next entry")
                    break
                j += 1

            if end_marker_idx is None:
                errors.append(f"Unclosed MGL-BEGIN {entry_id} in section {sec_name}")
                break

            block_lines = body_lines[i + 1 : end_marker_idx]
            parsed = _parse_entry_block(entry_id, sec_name, block_lines)
            parsed["raw_block"] = "\n".join(body_lines[i : end_marker_idx + 1])
            entries.append(parsed)
            all_entries.append(parsed)
            i = end_marker_idx + 1

        if entries and has_placeholder:
            errors.append(f"Section ## {sec_name} still contains '{EMPTY_PLACEHOLDER}' alongside entries")
        if layout == "polarity" and not entries and not has_placeholder:
            errors.append(f"Empty section ## {sec_name} is missing placeholder '{EMPTY_PLACEHOLDER}'")

        sections[sec_name] = {
            "start_line": start_line,
            "end_line": end_line,
            "body_text": body_text,
            "entries": entries,
        }

    # Check markers appearing before any heading.
    first_heading_line = raw_headings[0][1] if raw_headings else len(lines)
    for line in lines[:first_heading_line]:
        if re.match(r"^<!--\s*MGL-(?:BEGIN|END)\s+", line.strip()):
            errors.append(f"Principle marker found before any section heading: {line.strip()}")

    return {"layout": layout, "sections": sections, "entries": all_entries, "parse_errors": errors}


def _parse_entry_block(entry_id: str, section_name: str, block_lines: List[str]) -> Dict[str, Any]:
    title = None
    fields: Dict[str, str] = {}
    evidence_lines: List[Dict[str, Any]] = []
    in_evidence = False

    for line in block_lines:
        stripped = line.strip()
        if not stripped:
            continue
        m_head = re.match(r"^###\s+(MGL-\d{3,})\s+[—-]\s+(.+)$", stripped)
        if m_head:
            title = m_head.group(2).strip()
            in_evidence = False
            continue
        m_field = re.match(r"^-\s+\*\*([^*:]+):\*\*\s*(.*)$", stripped)
        if m_field:
            key = m_field.group(1).strip()
            val = m_field.group(2).strip()
            fields[key] = val
            in_evidence = key == "Evidence"
            if in_evidence and val:
                for seg in [s.strip() for s in val.split(";") if s.strip()]:
                    evidence_lines.append(_parse_evidence_line(seg, inline=True))
            continue
        if in_evidence and re.match(r"^\s+-\s+", line):
            evidence_lines.append(_parse_evidence_line(line, inline=False))

    return {
        "id": entry_id,
        "section": section_name,
        "title": title,
        "fields": fields,
        "evidence": evidence_lines,
    }


def _cited_reports_index(entries: List[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    cited: Dict[str, Dict[str, Any]] = {}
    for entry in entries:
        for ev in entry.get("evidence", []):
            paths = ev.get("all_report_paths") or ([ev["report_path"]] if ev.get("report_path") else [])
            for rpath in paths:
                rec = cited.setdefault(
                    rpath,
                    {"principle_ids": [], "mc_ids": [], "fingerprints": []},
                )
                if entry["id"] not in rec["principle_ids"]:
                    rec["principle_ids"].append(entry["id"])
                if ev.get("mc_id") and ev["mc_id"] not in rec["mc_ids"]:
                    rec["mc_ids"].append(ev["mc_id"])
                if ev.get("fingerprint") and ev["fingerprint"] not in rec["fingerprints"]:
                    rec["fingerprints"].append(ev["fingerprint"])
    return cited


def _inspect_report_file(path: Path, root: Path, cited_idx: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    rel = _repo_rel(path, root)
    mtime_iso = dt.datetime.fromtimestamp(path.stat().st_mtime, tz=dt.timezone.utc).isoformat()
    mtime_ts = path.stat().st_mtime

    if path.suffix.lower() == ".md":
        cite = cited_idx.get(rel, {})
        return {
            "path": rel,
            "kind": "markdown_fallback",
            "valid": True,
            "status": "unknown",
            "project_dir": _project_key_from_report_path(rel),
            "target": None,
            "verdict": None,
            "mtime": mtime_iso,
            "mtime_ts": mtime_ts,
            "already_cited": bool(cite),
            "cited_in_principles": cite.get("principle_ids", []),
            "processing_status": "already_processed" if cite else "unprocessed",
        }

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {"path": rel, "kind": "json", "valid": False, "error": f"Invalid JSON: {exc}"}

    ok, reason = is_consolidated_media_review(data)
    if not ok:
        return {"path": rel, "kind": "json", "valid": False, "error": reason}

    target = data.get("target", {})
    verdict = data.get("verdict", {})
    fp = target.get("version_or_fingerprint")
    cite = cited_idx.get(rel, {})
    cited_fps = cite.get("fingerprints", [])

    if not cite:
        proc_status = "unprocessed"
    elif fp and cited_fps and not any(fp.startswith(cfp) or cfp.startswith(fp) for cfp in cited_fps):
        proc_status = "updated_render_review"
    else:
        proc_status = "already_processed"

    return {
        "path": rel,
        "kind": "consolidated_json",
        "valid": True,
        "status": data.get("status"),
        "project_dir": _project_key_from_report_path(rel),
        "target_slug": target.get("path_or_slug"),
        "title": target.get("title"),
        "video_type": target.get("video_type"),
        "render_freshness": target.get("render_freshness"),
        "version_or_fingerprint": fp,
        "verdict": verdict.get("overall_status"),
        "confidence": verdict.get("confidence"),
        "findings_count": len(data.get("findings", [])),
        "strengths_count": len(data.get("strengths", [])),
        "not_assessed_count": len(data.get("not_assessed", [])),
        "mtime": mtime_iso,
        "mtime_ts": mtime_ts,
        "already_cited": bool(cite),
        "cited_in_principles": cite.get("principle_ids", []),
        "cited_mc_ids": cite.get("mc_ids", []),
        "processing_status": proc_status,
    }


def discover_reports(
    root: Path,
    explicit_path: Optional[Path] = None,
    principles_path: Path = DEFAULT_PRINCIPLES,
) -> Dict[str, Any]:
    """Locate consolidated media-critic reports without processing unrelated JSONs."""
    cited_idx: Dict[str, Dict[str, Any]] = {}
    if principles_path.exists():
        parsed = parse_principles(principles_path.read_text(encoding="utf-8"))
        cited_idx = _cited_reports_index(parsed["entries"])

    candidates: List[Dict[str, Any]] = []
    rejected: List[Dict[str, Any]] = []
    ignored_qa_json: List[str] = []

    if explicit_path is not None:
        target_p = explicit_path if explicit_path.is_absolute() else (root / explicit_path)
        if not target_p.exists():
            return {
                "mode": "explicit",
                "selection_state": "path_not_found",
                "error": f"Explicit path does not exist: {explicit_path}",
                "reports": [],
                "latest_per_project": [],
                "rejected": [],
            }
        if target_p.is_file():
            if target_p.suffix.lower() == ".json" or target_p.name == "media-review.md":
                info = _inspect_report_file(target_p, root, cited_idx)
                if info["valid"]:
                    candidates.append(info)
                else:
                    rejected.append(info)
            else:
                rejected.append(
                    {"path": _repo_rel(target_p, root), "valid": False, "error": "Unsupported file type"}
                )
        else:
            # Explicit directory: accept media-review.json in that directory or in <dir>/qa/media-review/
            search_dirs = [target_p, target_p / "qa" / "media-review"]
            found_file = None
            for d in search_dirs:
                if (d / "media-review.json").is_file():
                    found_file = d / "media-review.json"
                    break
            if found_file is None:
                for d in search_dirs:
                    if (d / "media-review.md").is_file():
                        found_file = d / "media-review.md"
                        break
            if found_file is not None:
                info = _inspect_report_file(found_file, root, cited_idx)
                if info["valid"]:
                    candidates.append(info)
                else:
                    rejected.append(info)
            else:
                return {
                    "mode": "explicit",
                    "selection_state": "not_found_in_directory",
                    "error": f"No media-review.json or media-review.md found in {explicit_path}",
                    "reports": [],
                    "latest_per_project": [],
                    "rejected": [],
                }
        state = "single_candidate" if len(candidates) == 1 else "rejected_or_missing"
        return {
            "mode": "explicit",
            "selection_state": state,
            "established_convention": "projects/**/qa/media-review/media-review.json",
            "reports": candidates,
            "latest_per_project": candidates,
            "rejected": rejected,
            "ignored_unrelated_json_count": 0,
        }

    projects_dir = root / "projects"
    if not projects_dir.exists():
        return {
            "mode": "auto",
            "selection_state": "unestablished_or_empty",
            "established_convention": "projects/**/qa/media-review/media-review.json",
            "reports": [],
            "latest_per_project": [],
            "rejected": [],
            "ignored_unrelated_json_count": 0,
        }

    # Count unrelated JSONs under projects/**/qa/ solely to verify filtering behavior without parsing them as reports.
    for qa_json in sorted(projects_dir.rglob("qa/**/*.json")):
        if qa_json.name != "media-review.json":
            ignored_qa_json.append(_repo_rel(qa_json, root))

    seen_review_dirs: Set[Path] = set()
    for mr_dir in sorted(projects_dir.rglob("qa/media-review")):
        if not mr_dir.is_dir():
            continue
        rel_parts = mr_dir.relative_to(projects_dir).parts
        if "archive" in rel_parts or "renders" in rel_parts:
            continue
        if mr_dir in seen_review_dirs:
            continue
        seen_review_dirs.add(mr_dir)

        json_report = mr_dir / "media-review.json"
        md_report = mr_dir / "media-review.md"
        if json_report.is_file():
            info = _inspect_report_file(json_report, root, cited_idx)
            if info["valid"]:
                candidates.append(info)
            else:
                rejected.append(info)
        elif md_report.is_file():
            candidates.append(_inspect_report_file(md_report, root, cited_idx))

    # Select latest relevant report per project_dir (preferring non-blocked, current render, newest mtime).
    by_project: Dict[str, List[Dict[str, Any]]] = {}
    for rep in candidates:
        by_project.setdefault(rep["project_dir"], []).append(rep)

    latest_per_project: List[Dict[str, Any]] = []
    for _, items in sorted(by_project.items()):
        items_sorted = sorted(
            items,
            key=lambda r: (
                r.get("status") != "blocked",
                r.get("render_freshness") == "current",
                r.get("kind") == "consolidated_json",
                r.get("mtime_ts", 0.0),
            ),
            reverse=True,
        )
        latest_per_project.append(items_sorted[0])

    latest_per_project.sort(key=lambda r: r.get("mtime_ts", 0.0), reverse=True)
    unprocessed_latest = [
        r for r in latest_per_project
        if r.get("processing_status") in {"unprocessed", "updated_render_review"}
        and r.get("status") != "blocked"
    ]

    if not candidates:
        sel_state = "unestablished_or_empty"
    elif not unprocessed_latest:
        sel_state = "all_already_processed"
    elif len(unprocessed_latest) == 1:
        sel_state = "single_candidate"
    else:
        sel_state = "multiple_candidates"

    return {
        "mode": "auto",
        "selection_state": sel_state,
        "established_convention": "projects/**/qa/media-review/media-review.json",
        "reports": candidates,
        "latest_per_project": latest_per_project,
        "unprocessed_latest": unprocessed_latest,
        "rejected": rejected,
        "ignored_unrelated_json_count": len(ignored_qa_json),
    }


def _evidence_report_paths(ev: Dict[str, Any]) -> List[str]:
    paths = ev.get("all_report_paths") or ([ev["report_path"]] if ev.get("report_path") else [])
    return [p for p in paths if p]


def _is_explicit_project_report(rel_path: str) -> bool:
    norm = rel_path.replace("\\", "/")
    return norm.startswith("projects/") or "/qa/" in norm


def _analyze_evidence_items(ev_list: List[Dict[str, Any]]) -> Dict[str, Any]:
    distinct_reports: Set[Tuple[str, str]] = set()
    explicit_projects: Set[str] = set()
    fallback_projects: Set[str] = set()
    has_summary_source = False

    for ev in ev_list:
        fp = ev.get("fingerprint") or ""
        paths = _evidence_report_paths(ev)
        for rpath in paths:
            distinct_reports.add((rpath, fp))
            if not ev.get("target") and not _is_explicit_project_report(rpath):
                has_summary_source = True
            if _is_explicit_project_report(rpath):
                explicit_projects.add(_project_key_from_report_path(rpath))
        if ev.get("target") and ev.get("project_key"):
            explicit_projects.add(ev["project_key"])
        elif ev.get("project_key"):
            fallback_projects.add(ev["project_key"])

    return {
        "distinct_reports": distinct_reports,
        "explicit_projects": explicit_projects,
        "fallback_projects": fallback_projects,
        "has_summary_source": has_summary_source,
        "has_owner_ruling": any("owner ruling" in ev.get("raw", "").lower() for ev in ev_list),
    }


def _check_entry_rules(
    entry: Dict[str, Any],
    errors: List[str],
    warnings: List[str],
    layout: str = "polarity",
) -> None:
    eid = entry["id"]
    sec = entry["section"]
    fields = entry["fields"]

    if not entry.get("title"):
        errors.append(f"{eid}: missing or malformed heading '### {eid} — <title>'")

    required = [
        "Type", "Rule", "Applies when", "Reason", "Scope", "Status",
        "Confidence", "Evidence count", "First observed", "Last reinforced", "Evidence",
    ]
    for req in required:
        if req not in fields:
            errors.append(f"{eid}: missing required field '- **{req}:**'")

    rtype = fields.get("Type", "")
    if rtype not in SECTIONS:
        errors.append(f"{eid}: invalid Type '{rtype}'")
    elif layout == "polarity" and rtype != sec:
        errors.append(f"{eid}: Type '{rtype}' does not match section '## {sec}'")

    scope = fields.get("Scope", "")
    if scope and scope not in ALLOWED_SCOPES:
        errors.append(f"{eid}: invalid Scope '{scope}' (expected one of {sorted(ALLOWED_SCOPES)})")

    status = fields.get("Status", "")
    if status and status not in ALLOWED_STATUSES:
        errors.append(f"{eid}: invalid Status '{status}' (expected Candidate or Validated)")

    conf = fields.get("Confidence", "")
    if conf and conf not in ALLOWED_CONFIDENCES:
        errors.append(f"{eid}: invalid Confidence '{conf}' (expected High, Medium, or Low)")

    for date_key in ("First observed", "Last reinforced"):
        val = fields.get(date_key, "")
        if val and not re.match(r"^\d{4}-\d{2}-\d{2}$", val):
            errors.append(f"{eid}: {date_key} '{val}' is not YYYY-MM-DD")

    ev_list = entry.get("evidence", [])
    if not ev_list:
        errors.append(f"{eid}: must include at least one grounded evidence bullet under '- **Evidence:**'")

    # Check duplicate evidence citations inside the same entry.
    seen_ev_keys: Set[Tuple[str, str]] = set()
    for ev in ev_list:
        rpath = ev.get("report_path") or ev.get("raw")
        mc = ev.get("mc_id") or ""
        fp = ev.get("fingerprint") or ""
        ev_key = (rpath, mc or fp or ev.get("raw"))
        if ev_key in seen_ev_keys:
            errors.append(f"{eid}: duplicate evidence reference ({rpath} {mc})")
        seen_ev_keys.add(ev_key)

    ev_stats = _analyze_evidence_items(ev_list)
    distinct_reports = ev_stats["distinct_reports"]
    explicit_projects = ev_stats["explicit_projects"]
    has_summary_source = ev_stats["has_summary_source"]
    has_owner_ruling = ev_stats["has_owner_ruling"]

    ev_count_str = fields.get("Evidence count", "")
    m_cnt = re.search(r"(\d+)\s+(?:report|source)[s]?\s*/\s*(\d+)\s+project", ev_count_str)
    rep_cnt = int(m_cnt.group(1)) if m_cnt else None
    proj_cnt = int(m_cnt.group(2)) if m_cnt else None

    if rep_cnt is not None and distinct_reports and rep_cnt != len(distinct_reports):
        errors.append(
            f"{eid}: Evidence count says {rep_cnt} report(s), found {len(distinct_reports)} distinct report citation(s)"
        )

    if explicit_projects and not has_summary_source:
        if proj_cnt is not None and proj_cnt != len(explicit_projects):
            errors.append(
                f"{eid}: Evidence count says {proj_cnt} project(s), found {len(explicit_projects)} distinct project(s)"
            )
        effective_project_count = len(explicit_projects)
    elif has_summary_source:
        # Multi-film consolidated memory/doc summaries do not expose per-film paths on one line.
        min_projects = max(1, len(explicit_projects))
        if proj_cnt is not None:
            if proj_cnt < min_projects:
                errors.append(
                    f"{eid}: Evidence count says {proj_cnt} project(s), found at least {min_projects}"
                )
            effective_project_count = proj_cnt
        else:
            effective_project_count = min_projects
    else:
        effective_project_count = len(ev_stats["fallback_projects"]) or (1 if ev_list else 0)

    # Candidate / Validated consistency checks.
    if status == "Validated":
        if conf == "Low":
            errors.append(f"{eid}: Status cannot be Validated when Confidence is Low")
        if effective_project_count < 2 and not (has_owner_ruling and conf == "High"):
            if rtype in {"Prefer", "Refrain"}:
                errors.append(f"{eid}: {rtype} principle cannot be Validated from fewer than 2 distinct projects")
            elif conf != "High":
                errors.append(
                    f"{eid}: single-project {rtype} cannot be Validated unless Confidence is High and objective integrity applies"
                )
            else:
                warnings.append(
                    f"{eid}: Validated with 1 distinct project — confirm this is an objective correctness/integrity safeguard"
                )

    if rtype == "Never" and conf == "Low":
        errors.append(f"{eid}: Never rules must not have Low confidence")


def detect_entry_relations(entries: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
    """Detect duplicate IDs, near-duplicate rules, and potential polarity contradictions."""
    duplicates: List[Dict[str, Any]] = []
    contradictions: List[Dict[str, Any]] = []

    seen_ids: Dict[str, Dict[str, Any]] = {}
    for entry in entries:
        eid = entry["id"]
        if eid in seen_ids:
            duplicates.append(
                {"kind": "duplicate_id", "ids": [eid], "detail": f"Duplicate entry ID {eid}"}
            )
        seen_ids[eid] = entry

    for idx_a in range(len(entries)):
        for idx_b in range(idx_a + 1, len(entries)):
            a, b = entries[idx_a], entries[idx_b]
            rule_a = _tokenize(a["fields"].get("Rule", ""))
            rule_b = _tokenize(b["fields"].get("Rule", ""))
            cond_a = _tokenize(a["fields"].get("Applies when", ""))
            cond_b = _tokenize(b["fields"].get("Applies when", ""))

            j_rule = _jaccard(rule_a, rule_b)
            o_rule = _overlap_coeff(rule_a, rule_b)
            o_cond = _overlap_coeff(cond_a, cond_b) if (cond_a and cond_b) else 1.0

            a_pos = a["fields"].get("Type") in POSITIVE_TYPES
            b_pos = b["fields"].get("Type") in POSITIVE_TYPES

            if a_pos == b_pos:
                if j_rule >= 0.50 or (o_rule >= 0.75 and o_cond >= 0.40):
                    duplicates.append(
                        {
                            "kind": "similar_rule",
                            "ids": [a["id"], b["id"]],
                            "similarity": round(j_rule, 2),
                            "detail": (
                                f"{a['id']} and {b['id']} have high rule overlap "
                                f"(jaccard={j_rule:.2f}, overlap={o_rule:.2f}); merge instead of duplicating"
                            ),
                        }
                    )
            else:
                # Opposing polarity (Always/Prefer vs Refrain/Never) over overlapping subject + condition.
                if (j_rule >= 0.35 or o_rule >= 0.55) and o_cond >= 0.35:
                    contradictions.append(
                        {
                            "kind": "polarity_conflict",
                            "ids": [a["id"], b["id"]],
                            "similarity": round(o_rule, 2),
                            "detail": (
                                f"{a['id']} ({a['fields'].get('Type')}) and {b['id']} ({b['fields'].get('Type')}) "
                                f"oppose on overlapping subject/conditions (rule_overlap={o_rule:.2f}, cond_overlap={o_cond:.2f})"
                            ),
                        }
                    )

    return {"duplicates": duplicates, "contradictions": contradictions}


def validate_principles_text(text: str) -> Dict[str, Any]:
    parsed = parse_principles(text)
    errors = list(parsed["parse_errors"])
    warnings: List[str] = []
    layout = parsed.get("layout", "polarity")

    for entry in parsed["entries"]:
        _check_entry_rules(entry, errors, warnings, layout=layout)

    relations = detect_entry_relations(parsed["entries"])
    for dup in relations["duplicates"]:
        errors.append(dup["detail"])
    for con in relations["contradictions"]:
        errors.append(f"Contradiction detected: {con['detail']}")

    return {
        "valid": len(errors) == 0,
        "layout": layout,
        "entry_count": len(parsed["entries"]),
        "errors": errors,
        "warnings": warnings,
        "duplicates": relations["duplicates"],
        "contradictions": relations["contradictions"],
    }


def _format_entry_block(entry_id: str, payload: Dict[str, Any], evidence_lines: List[str]) -> str:
    lines = [
        f"<!-- MGL-BEGIN {entry_id} -->",
        f"### {entry_id} — {payload['title']}",
        "",
        f"- **Type:** {payload['type']}",
        f"- **Rule:** {payload['rule']}",
        f"- **Applies when:** {payload['applies_when']}",
        f"- **Reason:** {payload['reason']}",
        f"- **Scope:** {payload['scope']}",
        f"- **Status:** {payload['status']}",
        f"- **Confidence:** {payload['confidence']}",
        f"- **Evidence count:** {payload['evidence_count']}",
        f"- **First observed:** {payload['first_observed']}",
        f"- **Last reinforced:** {payload['last_reinforced']}",
    ]
    if payload.get("related_docs"):
        lines.append(f"- **Related docs:** {payload['related_docs']}")
    lines.append("- **Evidence:**")
    for ev in evidence_lines:
        lines.append(ev if ev.startswith("  - ") else f"  - {ev.lstrip('- ').strip()}")
    lines.append("")
    lines.append(f"<!-- MGL-END {entry_id} -->")
    return "\n".join(lines)


def _compute_evidence_counts(
    evidence_lines: List[str],
    prior_evidence_count: Optional[str] = None,
    prior_evidence_items: Optional[List[Dict[str, Any]]] = None,
) -> str:
    ev_items = [
        _parse_evidence_line(line if line.startswith("  - ") else f"  - {line}")
        for line in evidence_lines
    ]
    stats = _analyze_evidence_items(ev_items)
    r_cnt = max(len(stats["distinct_reports"]), 1 if evidence_lines else 0)

    if stats["has_summary_source"] and prior_evidence_count:
        m_cnt = re.search(r"(\d+)\s+(?:report|source)[s]?\s*/\s*(\d+)\s+project", prior_evidence_count)
        if m_cnt:
            prior_explicit = (
                _analyze_evidence_items(prior_evidence_items)["explicit_projects"]
                if prior_evidence_items else set()
            )
            prior_proj_baseline = max(1, int(m_cnt.group(2)) - len(prior_explicit))
            p_cnt = max(prior_proj_baseline + len(stats["explicit_projects"]), 1 if evidence_lines else 0)
        else:
            p_cnt = max(len(stats["explicit_projects"]) or len(stats["fallback_projects"]), 1 if evidence_lines else 0)
    else:
        p_cnt = max(len(stats["explicit_projects"]) or len(stats["fallback_projects"]), 1 if evidence_lines else 0)

    r_word = "report" if r_cnt == 1 else "reports"
    p_word = "project" if p_cnt == 1 else "projects"
    return f"{r_cnt} {r_word} / {p_cnt} {p_word}"


def _resolve_target_section(
    parsed: Dict[str, Any],
    candidate: Dict[str, Any],
    old_entry: Optional[Dict[str, Any]],
    payload_type: str,
) -> Tuple[Optional[str], Optional[str]]:
    if parsed.get("layout", "polarity") == "polarity":
        return payload_type, None

    req = candidate.get("section")
    if not req:
        if old_entry is not None:
            return old_entry["section"], None
        return "Additional learned principles", None

    req_clean = str(req).strip()
    sec_names = list(parsed["sections"].keys())

    for matcher in (
        lambda s: s.lower() == req_clean.lower(),
        lambda s: bool(re.match(rf"^{re.escape(req_clean.rstrip('.'))}\.\s+", s)),
        lambda s: re.sub(r"^\d+\.\s*", "", s).lower() == req_clean.lower(),
        lambda s: req_clean.lower() in s.lower(),
    ):
        matches = [s for s in sec_names if matcher(s)]
        if len(matches) == 1:
            return matches[0], None
        if len(matches) > 1:
            return None, f"Ambiguous topical section '{req_clean}': matches {matches}"

    return None, f"Unknown topical section '{req_clean}'; available sections: {sec_names}"


def upsert_principle(text: str, candidate: Dict[str, Any]) -> Tuple[bool, str, Dict[str, Any]]:
    """
    Insert or update a principle entry deterministically.

    Preserves stable ID, First observed, and all prior Evidence lines on update;
    detects duplicates and opposing contradictions; enforces Candidate/Validated rules.
    """
    parsed = parse_principles(text)
    if parsed["parse_errors"]:
        return False, text, {"errors": parsed["parse_errors"], "action": "rejected"}

    entries = parsed["entries"]
    target_id: Optional[str] = candidate.get("id")
    matched_entry: Optional[Dict[str, Any]] = None

    if target_id:
        for e in entries:
            if e["id"] == target_id:
                matched_entry = e
                break
        if matched_entry is None:
            return False, text, {"errors": [f"Target ID {target_id} not found for update"], "action": "rejected"}
    else:
        cand_rule_tok = _tokenize(candidate["rule"])
        cand_cond_tok = _tokenize(candidate["applies_when"])
        cand_pos = candidate["type"] in POSITIVE_TYPES
        for e in entries:
            e_rule_tok = _tokenize(e["fields"].get("Rule", ""))
            e_cond_tok = _tokenize(e["fields"].get("Applies when", ""))
            e_pos = e["fields"].get("Type") in POSITIVE_TYPES
            j_rule = _jaccard(cand_rule_tok, e_rule_tok)
            o_rule = _overlap_coeff(cand_rule_tok, e_rule_tok)
            o_cond = _overlap_coeff(cand_cond_tok, e_cond_tok) if (cand_cond_tok and e_cond_tok) else 1.0
            if e_pos == cand_pos and (j_rule >= 0.50 or (o_rule >= 0.75 and o_cond >= 0.40)):
                matched_entry = e
                break

    new_ev_items = candidate.get("evidence", [])
    if isinstance(new_ev_items, str):
        new_ev_items = [new_ev_items]

    today = candidate.get("date") or dt.date.today().isoformat()

    if matched_entry is not None:
        entry_id = matched_entry["id"]
        prior_lines = [ev["raw"] for ev in matched_entry["evidence"]]
        merged_lines = [f"  {l}" if l.startswith("- ") else f"  - {l}" for l in prior_lines]
        seen_keys: Set[Tuple[str, str]] = set()
        for ev in matched_entry["evidence"]:
            mc_or_fp = ev.get("mc_id") or ev.get("fingerprint") or ""
            seen_keys.add((ev.get("report_path") or ev["raw"], mc_or_fp or ev["raw"]))
            for rpath in _evidence_report_paths(ev):
                seen_keys.add((rpath, mc_or_fp))

        added_ev = 0
        for item in new_ev_items:
            formatted = item if item.startswith("  - ") else f"  - {item.lstrip('- ').strip()}"
            ev_parsed = _parse_evidence_line(formatted)
            mc_or_fp = ev_parsed.get("mc_id") or ev_parsed.get("fingerprint") or ""
            ev_key = (
                ev_parsed.get("report_path") or ev_parsed["raw"],
                mc_or_fp or ev_parsed["raw"],
            )
            item_paths = _evidence_report_paths(ev_parsed)
            is_dup = ev_key in seen_keys or (
                bool(item_paths) and all((rp, mc_or_fp) in seen_keys for rp in item_paths)
            )
            if not is_dup:
                merged_lines.append(formatted)
                seen_keys.add(ev_key)
                for rp in item_paths:
                    seen_keys.add((rp, mc_or_fp))
                added_ev += 1

        payload = {
            "title": candidate.get("title") or matched_entry["title"],
            "type": candidate.get("type") or matched_entry["fields"]["Type"],
            "rule": candidate.get("rule") or matched_entry["fields"]["Rule"],
            "applies_when": candidate.get("applies_when") or matched_entry["fields"]["Applies when"],
            "reason": candidate.get("reason") or matched_entry["fields"]["Reason"],
            "scope": candidate.get("scope") or matched_entry["fields"]["Scope"],
            "status": candidate.get("status") or matched_entry["fields"]["Status"],
            "confidence": candidate.get("confidence") or matched_entry["fields"]["Confidence"],
            "evidence_count": _compute_evidence_counts(
                merged_lines,
                prior_evidence_count=matched_entry["fields"].get("Evidence count"),
                prior_evidence_items=matched_entry.get("evidence"),
            ),
            "first_observed": matched_entry["fields"]["First observed"],
            "last_reinforced": candidate.get("last_reinforced") or today,
            "related_docs": candidate.get("related_docs") or matched_entry["fields"].get("Related docs"),
        }
        target_section, sec_err = _resolve_target_section(parsed, candidate, matched_entry, payload["type"])
        if sec_err or target_section is None:
            return False, text, {"action": "rejected", "id": entry_id, "errors": [sec_err or "Missing target section"]}
        action = (
            "updated"
            if added_ev or payload["rule"] != matched_entry["fields"]["Rule"] or target_section != matched_entry["section"]
            else "unchanged_duplicate_evidence"
        )
        new_block = _format_entry_block(entry_id, payload, merged_lines)
        updated_text = _replace_or_insert_block(text, parsed, matched_entry, target_section, new_block)
    else:
        max_num = max((int(e["id"].split("-")[1]) for e in entries), default=0)
        entry_id = f"MGL-{max_num + 1:03d}"
        merged_lines = [
            item if item.startswith("  - ") else f"  - {item.lstrip('- ').strip()}"
            for item in new_ev_items
        ]
        payload = {
            "title": candidate["title"],
            "type": candidate["type"],
            "rule": candidate["rule"],
            "applies_when": candidate["applies_when"],
            "reason": candidate["reason"],
            "scope": candidate["scope"],
            "status": candidate["status"],
            "confidence": candidate["confidence"],
            "evidence_count": _compute_evidence_counts(merged_lines),
            "first_observed": candidate.get("first_observed") or today,
            "last_reinforced": candidate.get("last_reinforced") or today,
            "related_docs": candidate.get("related_docs"),
        }
        target_section, sec_err = _resolve_target_section(parsed, candidate, None, payload["type"])
        if sec_err or target_section is None:
            return False, text, {"action": "rejected", "id": entry_id, "errors": [sec_err or "Missing target section"]}
        action = "added"
        new_block = _format_entry_block(entry_id, payload, merged_lines)
        updated_text = _replace_or_insert_block(text, parsed, None, target_section, new_block)

    validation = validate_principles_text(updated_text)
    if not validation["valid"]:
        return False, text, {
            "action": "rejected",
            "id": entry_id,
            "errors": validation["errors"],
            "warnings": validation["warnings"],
        }

    return True, updated_text, {
        "action": action,
        "id": entry_id,
        "section": target_section,
        "warnings": validation["warnings"],
        "entry_count": validation["entry_count"],
    }


def _replace_or_insert_block(
    text: str,
    parsed: Dict[str, Any],
    old_entry: Optional[Dict[str, Any]],
    target_section: str,
    new_block: str,
) -> str:
    working = text
    layout = parsed.get("layout", "polarity")
    if old_entry is not None:
        if old_entry["section"] == target_section:
            return working.replace(old_entry["raw_block"], new_block, 1)
        # Reclassification: remove from old section, insert into target section.
        working = re.sub(
            re.escape(old_entry["raw_block"]) + r"\n*",
            "",
            working,
            count=1,
        )
        re_parsed = parse_principles(working)
        old_sec_info = re_parsed["sections"][old_entry["section"]]
        if layout == "polarity" and not old_sec_info["entries"]:
            working = _insert_placeholder_after_section_intro(working, old_entry["section"])
        parsed = parse_principles(working)

    if target_section not in parsed["sections"]:
        lines = working.splitlines()
        insert_idx = len(lines)
        has_following_hr = False
        for idx, ln in enumerate(lines):
            m_any = re.match(r"^##\s+(.+?)\s*$", ln)
            if m_any and _is_meta_section(m_any.group(1)):
                prev = idx - 1
                while prev >= 0 and not lines[prev].strip():
                    prev -= 1
                if prev >= 0 and lines[prev].strip() == "---":
                    insert_idx = prev
                    has_following_hr = True
                else:
                    insert_idx = idx
                break
        prefix = ["---", ""] if has_following_hr else []
        suffix = [] if has_following_hr else ["---", ""]
        block_lines = prefix + [f"## {target_section}", "", new_block, ""] + suffix
        rebuilt = lines[:insert_idx] + block_lines + lines[insert_idx:]
        return "\n".join(rebuilt).rstrip() + "\n"

    sec_info = parsed["sections"][target_section]
    lines = working.splitlines()
    start_l = sec_info["start_line"]
    end_l = sec_info["end_line"]
    sec_slice = lines[start_l + 1 : end_l]

    cleaned_slice = [ln for ln in sec_slice if ln.strip() != EMPTY_PLACEHOLDER]
    trailing_hr = False
    while cleaned_slice and not cleaned_slice[-1].strip():
        cleaned_slice.pop()
    if cleaned_slice and cleaned_slice[-1].strip() == "---":
        trailing_hr = True
        cleaned_slice.pop()
        while cleaned_slice and not cleaned_slice[-1].strip():
            cleaned_slice.pop()
    new_slice = cleaned_slice + ["", new_block, ""]
    if trailing_hr:
        new_slice.extend(["---", ""])
    rebuilt = lines[: start_l + 1] + new_slice + lines[end_l:]
    return "\n".join(rebuilt).rstrip() + "\n"


def _insert_placeholder_after_section_intro(text: str, section_name: str) -> str:
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        if re.match(rf"^##\s+{re.escape(section_name)}\s*$", ln):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("## "):
                if lines[j].strip() == "---":
                    break
                j += 1
            while j > i + 1 and not lines[j - 1].strip():
                j -= 1
            lines.insert(j, EMPTY_PLACEHOLDER)
            lines.insert(j, "")
            break
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Motion Graphics Learning helper CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_disc = sub.add_parser("discover", help="Locate consolidated media-critic reports")
    p_disc.add_argument("--path", type=Path, help="Explicit report file, qa/media-review dir, or project dir")
    p_disc.add_argument("--principles", type=Path, default=DEFAULT_PRINCIPLES)
    p_disc.add_argument("--root", type=Path, default=REPO_ROOT)
    p_disc.add_argument("--json", action="store_true")

    p_val = sub.add_parser("validate", help="Validate principles file structure, thresholds, and conflicts")
    p_val.add_argument("--principles", type=Path, default=DEFAULT_PRINCIPLES)
    p_val.add_argument("--json", action="store_true")

    p_up = sub.add_parser("upsert", help="Upsert one candidate/validated principle JSON payload")
    p_up.add_argument("--principles", type=Path, default=DEFAULT_PRINCIPLES)
    p_up.add_argument("--entry-json", type=Path, required=True)
    p_up.add_argument(
        "--section",
        help="Target topical section (name, number, or unique substring) when using a topic-organized principles file",
    )
    p_up.add_argument("--dry-run", action="store_true")
    p_up.add_argument("--json", action="store_true")

    args = parser.parse_args()

    if args.cmd == "discover":
        res = discover_reports(args.root, args.path, args.principles)
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            print(f"Discovery mode: {res['mode']} | state: {res['selection_state']}")
            print(f"Convention: {res['established_convention']}")
            print(f"Ignored unrelated QA JSONs: {res['ignored_unrelated_json_count']}")
            for r in res.get("latest_per_project", []):
                print(
                    f"  - {r['path']} [{r['status']}; {r.get('verdict')}; "
                    f"freshness={r.get('render_freshness')}; {r['processing_status']}]"
                )
            for rej in res.get("rejected", []):
                print(f"  [REJECTED] {rej['path']}: {rej.get('error')}")
        return 0 if res["selection_state"] not in {"path_not_found", "not_found_in_directory", "rejected_or_missing"} else 1

    if args.cmd == "validate":
        if not args.principles.exists():
            print(f"Principles file not found: {args.principles}", file=sys.stderr)
            return 1
        res = validate_principles_text(args.principles.read_text(encoding="utf-8"))
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            print(f"Valid: {res['valid']} | Entries: {res['entry_count']}")
            for w in res["warnings"]:
                print(f"  [WARN] {w}")
            for e in res["errors"]:
                print(f"  [FAIL] {e}")
        return 0 if res["valid"] else 1

    if args.cmd == "upsert":
        if not args.principles.exists():
            print(f"Principles file not found: {args.principles}", file=sys.stderr)
            return 1
        candidate = json.loads(args.entry_json.read_text(encoding="utf-8"))
        if args.section:
            candidate.setdefault("section", args.section)
        ok, new_text, info = upsert_principle(args.principles.read_text(encoding="utf-8"), candidate)
        if ok and not args.dry_run:
            tmp = args.principles.with_suffix(".md.tmp")
            tmp.write_text(new_text, encoding="utf-8")
            os.replace(tmp, args.principles)
        if args.json:
            print(json.dumps({"ok": ok, **info}, indent=2))
        else:
            print(f"Upsert ok={ok}: {info}")
        return 0 if ok else 1

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
