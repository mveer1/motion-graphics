"""Shared discovery and resolution helpers for projects/.

Supports both flat (`projects/<slug>/`) and category-grouped
(`projects/<category>/<slug>/`) layouts as well as legacy multi-version
project directories (`projects/<category>/<slug>/<version>/`).
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import List, Optional, Set

ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_PROJECTS_DIR = ROOT / "projects"
CATEGORIES_SPEC = ROOT / "specs" / "categories.json"
SKIP_PARTS = {"archive", "node_modules", ".hyperframes", "_studio", "__pycache__"}
PROJECT_MARKERS = ("project.json", "brief.json", "research.json", "storyboard.json")


def load_category_ids(spec_path: Path = CATEGORIES_SPEC) -> Set[str]:
    """Return known subject category IDs from specs/categories.json."""
    try:
        data = json.loads(spec_path.read_text(encoding="utf-8"))
        return {c["id"] for c in data.get("categories", []) if isinstance(c, dict) and c.get("id")}
    except (OSError, ValueError):
        return set()


def is_project_dir(d: Path) -> bool:
    """True when `d` looks like a concrete project or version folder."""
    return d.is_dir() and (any((d / m).exists() for m in PROJECT_MARKERS) or (d / "src").is_dir())


def is_version_container(d: Path, *, include_archive: bool = False) -> bool:
    """True when `d` is a multi-version legacy project group (e.g. masala-chai/)."""
    if not d.is_dir() or is_project_dir(d):
        return False
    for child in d.iterdir():
        if not child.is_dir() or child.name.startswith((".", "_")):
            continue
        if child.name == "archive" and not include_archive:
            continue
        if is_project_dir(child) or (child / "renders").is_dir():
            return True
    return False


def is_category_dir(d: Path, projects_dir: Path = DEFAULT_PROJECTS_DIR, category_ids: Optional[Set[str]] = None) -> bool:
    """True when `d` is a category grouping directory directly under `projects_dir`."""
    cats = category_ids if category_ids is not None else load_category_ids()
    return d.is_dir() and d.parent == projects_dir and d.name in cats and not is_project_dir(d)


def is_category_grouped(pdir: Path, projects_dir: Path = DEFAULT_PROJECTS_DIR, category_ids: Optional[Set[str]] = None) -> bool:
    """True when `pdir` sits directly inside a category directory (`projects/<cat>/<slug>`)."""
    cats = category_ids if category_ids is not None else load_category_ids()
    return pdir.parent != projects_dir and pdir.parent.parent == projects_dir and pdir.parent.name in cats


def iter_project_roots(projects_dir: Path = DEFAULT_PROJECTS_DIR, category_ids: Optional[Set[str]] = None) -> List[Path]:
    """Return top-level project folders across flat and category-grouped layouts."""
    if not projects_dir.is_dir():
        return []
    cats = category_ids if category_ids is not None else load_category_ids()
    roots: List[Path] = []
    for d in sorted(projects_dir.iterdir()):
        if not d.is_dir() or d.name.startswith((".", "_")) or d.name == "archive":
            continue
        if is_category_dir(d, projects_dir, cats):
            for sub in sorted(d.iterdir()):
                if sub.is_dir() and not sub.name.startswith((".", "_")) and sub.name != "archive":
                    roots.append(sub)
        else:
            roots.append(d)
    return sorted(roots, key=lambda p: (p.name, p.as_posix()))


def iter_studio_projects(
    projects_dir: Path = DEFAULT_PROJECTS_DIR,
    *,
    include_versions: bool = False,
    include_archive: bool = False,
    category_ids: Optional[Set[str]] = None,
) -> List[Path]:
    """Return studio projects (those containing `project.json`)."""
    if not projects_dir.is_dir():
        return []
    if not include_versions:
        return [root for root in iter_project_roots(projects_dir, category_ids) if (root / "project.json").exists()]
    out: List[Path] = []
    skip = SKIP_PARTS - ({"archive"} if include_archive else set())
    for dirpath, dirnames, filenames in os.walk(projects_dir):
        dirnames[:] = sorted(d for d in dirnames if d not in skip and not d.startswith((".", "_")))
        cur = Path(dirpath)
        if "project.json" in filenames:
            out.append(cur)
            # A concrete studio project never nests another project inside src/, qa/, renders/, etc.
            dirnames[:] = []
    return sorted(out)


def resolve_project(
    ref: str,
    projects_dir: Path = DEFAULT_PROJECTS_DIR,
    *,
    allow_group: bool = False,
    category_ids: Optional[Set[str]] = None,
) -> Optional[Path]:
    """Resolve a slug, `<category>/<slug>`, `<group>/<version>`, project.json slug, or path."""
    ref_str = str(ref).strip().rstrip("/")
    if not ref_str:
        return None
    cats = category_ids if category_ids is not None else load_category_ids()
    want_archive = "archive" in Path(ref_str).parts

    def _accept(d: Path) -> bool:
        return is_project_dir(d) or (allow_group and is_version_container(d, include_archive=want_archive))

    if projects_dir.is_dir():
        cand = projects_dir / ref_str
        if cand.is_dir() and not is_category_dir(cand, projects_dir, cats) and _accept(cand):
            return cand

    p = Path(ref_str)
    if p.is_dir():
        rp = p.resolve()
        try:
            proj_res = projects_dir.resolve()
        except OSError:
            proj_res = projects_dir
        if not is_category_dir(rp, proj_res, cats):
            if _accept(rp) or proj_res not in rp.parents:
                return rp

    if not projects_dir.is_dir():
        return None

    candidates: List[Path] = []
    skip = SKIP_PARTS - ({"archive"} if want_archive else set())
    for dirpath, dirnames, _filenames in os.walk(projects_dir):
        dirnames[:] = sorted(d for d in dirnames if d not in skip and not d.startswith((".", "_")))
        d = Path(dirpath)
        if d == projects_dir or is_category_dir(d, projects_dir, cats):
            continue
        if _accept(d):
            candidates.append(d)
        if is_project_dir(d):
            # Prune renders/, audio/, qa/, src/, node_modules/ under concrete projects
            dirnames[:] = []

    # 1. Exact relative path under projects_dir
    for d in candidates:
        if d.relative_to(projects_dir).as_posix() == ref_str:
            return d

    # 2. Trailing path match (e.g., "masala-chai/v1-recipe" -> "science/masala-chai/v1-recipe")
    suffix = "/" + ref_str
    suffix_hits = [d for d in candidates if d.relative_to(projects_dir).as_posix().endswith(suffix)]
    if len(suffix_hits) == 1:
        return suffix_hits[0]

    # 3. Direct folder-name match (prefer top-level project roots when unique)
    roots = set(iter_project_roots(projects_dir, cats))
    root_name_hits = [d for d in candidates if d in roots and d.name == ref_str]
    if len(root_name_hits) == 1:
        return root_name_hits[0]
    name_hits = [d for d in candidates if d.name == ref_str]
    if len(name_hits) == 1:
        return name_hits[0]

    # 4. Match declared project.json slug
    slug_hits: List[Path] = []
    for d in candidates:
        pj = d / "project.json"
        if pj.exists():
            try:
                if json.loads(pj.read_text(encoding="utf-8")).get("slug") == ref_str:
                    slug_hits.append(d)
            except (OSError, ValueError):
                pass
    if len(slug_hits) == 1:
        return slug_hits[0]
    if slug_hits:
        return slug_hits[0]

    return None


def resolve_project_subpath(rel_path: str, projects_dir: Path = DEFAULT_PROJECTS_DIR) -> Optional[Path]:
    """Resolve a repo-relative `projects/...` file/dir path across flat and category layouts."""
    if not rel_path.startswith("projects/") or not projects_dir.is_dir():
        return None
    tail = rel_path[len("projects/"):]
    direct = projects_dir / tail
    if direct.exists():
        return direct
    cats = load_category_ids()
    for d in sorted(projects_dir.iterdir()):
        if is_category_dir(d, projects_dir, cats):
            cand = d / tail
            if cand.exists():
                return cand
    return None


def project_category(
    pdir: Path,
    projects_dir: Path = DEFAULT_PROJECTS_DIR,
    category_ids: Optional[Set[str]] = None,
) -> Optional[str]:
    """Return the primary category for `pdir` from its folder placement or `brief.json`."""
    cats = category_ids if category_ids is not None else load_category_ids()
    if is_category_grouped(pdir, projects_dir, cats):
        return pdir.parent.name
    # Versioned project nested under projects/<category>/<group>/<version>
    if pdir.parent != projects_dir and pdir.parent.parent != projects_dir and pdir.parent.parent.parent == projects_dir:
        if pdir.parent.parent.name in cats:
            return pdir.parent.parent.name
    bp = pdir / "brief.json"
    if bp.exists():
        try:
            brief_cats = json.loads(bp.read_text(encoding="utf-8")).get("categories") or []
            if brief_cats and brief_cats[0] in cats:
                return brief_cats[0]
        except (OSError, ValueError):
            pass
    return None


def legacy_delivery_path(
    pdir: Path,
    out_dir: Path,
    projects_dir: Path = DEFAULT_PROJECTS_DIR,
    category_ids: Optional[Set[str]] = None,
) -> Path:
    """Return the out/<category>/<slug>.mp4 (or out/<slug>.mp4) path for legacy shell builds."""
    cats = category_ids if category_ids is not None else load_category_ids()
    cat = project_category(pdir, projects_dir, cats)
    if cat and pdir.parent.parent == projects_dir / cat:
        slug = pdir.parent.name
    else:
        slug = pdir.name
    return (out_dir / cat / f"{slug}.mp4") if cat else (out_dir / f"{slug}.mp4")
