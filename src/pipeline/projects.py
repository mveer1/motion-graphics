"""Shared discovery and resolution helpers for projects/.

Supports flat (`projects/<slug>/`), category/module-grouped
(`projects/<category_or_module>/<slug>/`), module+series-grouped
(`projects/<module>/<series>/<slug>/`), and legacy multi-version
project directories (e.g. `projects/<category>/<slug>/<version>/`).

A directory directly under `projects/` with `module.json` is a module
container; a directory under a module/category with `series.json` is a
series container. Neither is treated as a concrete video project.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import List, Optional, Set, Tuple

ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_PROJECTS_DIR = ROOT / "projects"
CATEGORIES_SPEC = ROOT / "specs" / "categories.json"
MODULE_MANIFEST = "module.json"
SERIES_MANIFEST = "series.json"
SKIP_PARTS = {"archive", "node_modules", ".hyperframes", "_studio", "__pycache__"}
PROJECT_MARKERS = ("project.json", "brief.json", "research.json", "storyboard.json")


def _relative_parts(path: Path, base: Path) -> Optional[Tuple[str, ...]]:
    """Return path parts relative to base, handling symlinked roots like /var vs /private/var."""
    try:
        return path.relative_to(base).parts
    except ValueError:
        pass
    try:
        return path.resolve().relative_to(base.resolve()).parts
    except (OSError, ValueError):
        return None


def _same_dir(a: Path, b: Path) -> bool:
    if a == b:
        return True
    try:
        return a.resolve() == b.resolve()
    except OSError:
        return False


def load_category_ids(spec_path: Path = CATEGORIES_SPEC) -> Set[str]:
    """Return known subject category IDs from specs/categories.json."""
    try:
        data = json.loads(spec_path.read_text(encoding="utf-8"))
        return {c["id"] for c in data.get("categories", []) if isinstance(c, dict) and c.get("id")}
    except (OSError, ValueError):
        return set()


def _has_real_src(d: Path) -> bool:
    """True when `d/src` contains project files beyond caches/vendored runtime (e.g. `.hyperframes`, `_studio`)."""
    src = d / "src"
    if not src.is_dir():
        return False
    return any(c.name not in SKIP_PARTS and not c.name.startswith(".") for c in src.iterdir())


def is_project_dir(d: Path) -> bool:
    """True when `d` looks like a concrete project or version folder."""
    return d.is_dir() and (any((d / m).exists() for m in PROJECT_MARKERS) or _has_real_src(d))


def is_module_dir(d: Path, projects_dir: Path = DEFAULT_PROJECTS_DIR) -> bool:
    """True when `d` is a module container directly under `projects_dir` (`module.json`)."""
    return d.is_dir() and _same_dir(d.parent, projects_dir) and (d / MODULE_MANIFEST).is_file() and not is_project_dir(d)


def is_category_dir(d: Path, projects_dir: Path = DEFAULT_PROJECTS_DIR, category_ids: Optional[Set[str]] = None) -> bool:
    """True when `d` is a category grouping directory directly under `projects_dir`."""
    cats = category_ids if category_ids is not None else load_category_ids()
    return d.is_dir() and _same_dir(d.parent, projects_dir) and d.name in cats and not is_project_dir(d)


def is_top_container_dir(d: Path, projects_dir: Path = DEFAULT_PROJECTS_DIR, category_ids: Optional[Set[str]] = None) -> bool:
    """True when `d` is a module or category container directly under `projects_dir`."""
    return is_module_dir(d, projects_dir) or is_category_dir(d, projects_dir, category_ids)


def is_series_dir(d: Path, projects_dir: Path = DEFAULT_PROJECTS_DIR, category_ids: Optional[Set[str]] = None) -> bool:
    """True when `d` is a series container under a module/category (`series.json`)."""
    if not d.is_dir() or not (d / SERIES_MANIFEST).is_file() or is_project_dir(d):
        return False
    return is_top_container_dir(d.parent, projects_dir, category_ids)


def is_version_container(d: Path, *, include_archive: bool = False) -> bool:
    """True when `d` is a multi-version legacy project group (e.g. masala-chai/)."""
    if not d.is_dir() or is_project_dir(d):
        return False
    if (d / MODULE_MANIFEST).is_file() or (d / SERIES_MANIFEST).is_file():
        return False
    for child in d.iterdir():
        if not child.is_dir() or child.name.startswith((".", "_")):
            continue
        if child.name == "archive" and not include_archive:
            continue
        if is_project_dir(child) or (child / "renders").is_dir():
            return True
    return False


def is_category_grouped(pdir: Path, projects_dir: Path = DEFAULT_PROJECTS_DIR, category_ids: Optional[Set[str]] = None) -> bool:
    """True when `pdir` sits directly inside a category directory (`projects/<cat>/<slug>`)."""
    cats = category_ids if category_ids is not None else load_category_ids()
    parts = _relative_parts(pdir, projects_dir)
    return bool(parts and len(parts) == 2 and parts[0] in cats and not is_series_dir(pdir, projects_dir, cats))


def is_module_grouped(pdir: Path, projects_dir: Path = DEFAULT_PROJECTS_DIR) -> bool:
    """True when `pdir` sits directly inside a module directory (`projects/<module>/<slug>`)."""
    parts = _relative_parts(pdir, projects_dir)
    return bool(parts and len(parts) == 2 and is_module_dir(projects_dir / parts[0], projects_dir)
                and not is_series_dir(pdir, projects_dir))


def is_series_grouped(pdir: Path, projects_dir: Path = DEFAULT_PROJECTS_DIR, category_ids: Optional[Set[str]] = None) -> bool:
    """True when `pdir` sits directly inside a module/category series (`projects/<module>/<series>/<slug>`)."""
    cats = category_ids if category_ids is not None else load_category_ids()
    parts = _relative_parts(pdir, projects_dir)
    return bool(parts and len(parts) == 3 and is_series_dir(projects_dir / parts[0] / parts[1], projects_dir, cats))


def is_grouped_project(pdir: Path, projects_dir: Path = DEFAULT_PROJECTS_DIR, category_ids: Optional[Set[str]] = None) -> bool:
    """True when `pdir` is a regular project inside a category, module, or series container (not a legacy version)."""
    cats = category_ids if category_ids is not None else load_category_ids()
    return (
        is_category_grouped(pdir, projects_dir, cats)
        or is_module_grouped(pdir, projects_dir)
        or is_series_grouped(pdir, projects_dir, cats)
    )


def iter_module_dirs(projects_dir: Path = DEFAULT_PROJECTS_DIR) -> List[Path]:
    """Return sorted module directories (`projects/<module>/`) containing `module.json`."""
    if not projects_dir.is_dir():
        return []
    return [
        d for d in sorted(projects_dir.iterdir())
        if not d.name.startswith((".", "_")) and d.name != "archive" and is_module_dir(d, projects_dir)
    ]


def iter_series_dirs(
    projects_dir: Path = DEFAULT_PROJECTS_DIR,
    *,
    legacy_series_dir: Optional[Path] = None,
    category_ids: Optional[Set[str]] = None,
) -> List[Path]:
    """Return sorted series directories across `projects/<module>/<series>/` and optional legacy `series/<slug>/`."""
    cats = category_ids if category_ids is not None else load_category_ids()
    out: List[Path] = []
    if projects_dir.is_dir():
        for top in sorted(projects_dir.iterdir()):
            if not top.is_dir() or top.name.startswith((".", "_")) or top.name == "archive":
                continue
            if not is_top_container_dir(top, projects_dir, cats):
                continue
            for sub in sorted(top.iterdir()):
                if not sub.is_dir() or sub.name.startswith((".", "_")) or sub.name == "archive":
                    continue
                if is_series_dir(sub, projects_dir, cats):
                    out.append(sub)
    if legacy_series_dir and legacy_series_dir.is_dir():
        for sub in sorted(legacy_series_dir.iterdir()):
            if sub.is_dir() and not sub.name.startswith((".", "_")) and (sub / SERIES_MANIFEST).is_file():
                out.append(sub)
    return out


def iter_project_roots(projects_dir: Path = DEFAULT_PROJECTS_DIR, category_ids: Optional[Set[str]] = None) -> List[Path]:
    """Return top-level project folders across flat, category/module, and module+series layouts."""
    if not projects_dir.is_dir():
        return []
    cats = category_ids if category_ids is not None else load_category_ids()
    roots: List[Path] = []
    for d in sorted(projects_dir.iterdir()):
        if not d.is_dir() or d.name.startswith((".", "_")) or d.name == "archive":
            continue
        if is_top_container_dir(d, projects_dir, cats):
            for sub in sorted(d.iterdir()):
                if not sub.is_dir() or sub.name.startswith((".", "_")) or sub.name == "archive":
                    continue
                if is_series_dir(sub, projects_dir, cats):
                    for leaf in sorted(sub.iterdir()):
                        if leaf.is_dir() and not leaf.name.startswith((".", "_")) and leaf.name != "archive":
                            roots.append(leaf)
                else:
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
    """Resolve a slug, `<module>/<slug>`, `<module>/<series>/<slug>`, `<group>/<version>`, project.json slug, or path."""
    ref_str = str(ref).strip().rstrip("/")
    if not ref_str:
        return None
    cats = category_ids if category_ids is not None else load_category_ids()
    want_archive = "archive" in Path(ref_str).parts

    def _is_container(d: Path, base: Path) -> bool:
        return is_top_container_dir(d, base, cats) or is_series_dir(d, base, cats)

    def _accept(d: Path) -> bool:
        return is_project_dir(d) or (allow_group and is_version_container(d, include_archive=want_archive))

    if projects_dir.is_dir():
        cand = projects_dir / ref_str
        if cand.is_dir() and not _is_container(cand, projects_dir) and _accept(cand):
            return cand

    p = Path(ref_str)
    if p.is_dir():
        rp = p.resolve()
        try:
            proj_res = projects_dir.resolve()
        except OSError:
            proj_res = projects_dir
        if not _is_container(rp, proj_res):
            if _accept(rp) or proj_res not in rp.parents:
                return rp

    if not projects_dir.is_dir():
        return None

    candidates: List[Path] = []
    skip = SKIP_PARTS - ({"archive"} if want_archive else set())
    for dirpath, dirnames, _filenames in os.walk(projects_dir):
        dirnames[:] = sorted(d for d in dirnames if d not in skip and not d.startswith((".", "_")))
        d = Path(dirpath)
        if _same_dir(d, projects_dir) or _is_container(d, projects_dir):
            continue
        if _accept(d):
            candidates.append(d)
        if is_project_dir(d):
            # Prune renders/, audio/, qa/, src/, node_modules/ under concrete projects
            dirnames[:] = []

    # 1. Exact relative path under projects_dir
    for d in candidates:
        parts = _relative_parts(d, projects_dir)
        if parts and "/".join(parts) == ref_str:
            return d

    # 2. Trailing path match (e.g., "gym-101/chest-training-guide" or "masala-chai/v1-recipe")
    suffix = "/" + ref_str
    suffix_hits = []
    for d in candidates:
        parts = _relative_parts(d, projects_dir)
        if parts and ("/".join(parts)).endswith(suffix):
            suffix_hits.append(d)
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
    """Resolve a repo-relative `projects/...` file/dir path across flat, category/module, and series layouts."""
    if not rel_path.startswith("projects/") or not projects_dir.is_dir():
        return None
    tail = rel_path[len("projects/"):]
    direct = projects_dir / tail
    if direct.exists():
        return direct
    cats = load_category_ids()
    for d in sorted(projects_dir.iterdir()):
        if not is_top_container_dir(d, projects_dir, cats):
            continue
        cand = d / tail
        if cand.exists():
            return cand
        for sub in sorted(d.iterdir()):
            if is_series_dir(sub, projects_dir, cats):
                nested = sub / tail
                if nested.exists():
                    return nested
    return None


def project_module(pdir: Path, projects_dir: Path = DEFAULT_PROJECTS_DIR) -> Optional[str]:
    """Return the owning module slug if `pdir` sits inside `projects/<module>/` (with `module.json`)."""
    parts = _relative_parts(pdir, projects_dir)
    if parts and len(parts) >= 2 and is_module_dir(projects_dir / parts[0], projects_dir):
        return parts[0]
    return None


def project_series(
    pdir: Path,
    projects_dir: Path = DEFAULT_PROJECTS_DIR,
    category_ids: Optional[Set[str]] = None,
) -> Optional[str]:
    """Return the owning series slug if `pdir` sits inside `projects/<module>/<series_dir>/` (with `series.json`)."""
    cats = category_ids if category_ids is not None else load_category_ids()
    parts = _relative_parts(pdir, projects_dir)
    if parts and len(parts) >= 3 and is_series_dir(projects_dir / parts[0] / parts[1], projects_dir, cats):
        sp = projects_dir / parts[0] / parts[1] / SERIES_MANIFEST
        try:
            slug = json.loads(sp.read_text(encoding="utf-8")).get("slug")
            if slug:
                return slug
        except (OSError, ValueError):
            pass
        return parts[1]
    return None


def project_category(
    pdir: Path,
    projects_dir: Path = DEFAULT_PROJECTS_DIR,
    category_ids: Optional[Set[str]] = None,
) -> Optional[str]:
    """Return the primary category for `pdir` from its folder placement, `brief.json`, or owning `module.json`."""
    cats = category_ids if category_ids is not None else load_category_ids()
    parts = _relative_parts(pdir, projects_dir)
    if parts and len(parts) >= 2 and parts[0] in cats and not is_project_dir(projects_dir / parts[0]):
        return parts[0]
    bp = pdir / "brief.json"
    if bp.exists():
        try:
            brief_cats = json.loads(bp.read_text(encoding="utf-8")).get("categories") or []
            if brief_cats and brief_cats[0] in cats:
                return brief_cats[0]
        except (OSError, ValueError):
            pass
    mod = project_module(pdir, projects_dir)
    if mod:
        mp = projects_dir / mod / MODULE_MANIFEST
        try:
            mcats = json.loads(mp.read_text(encoding="utf-8")).get("categories") or []
            if mcats and mcats[0] in cats:
                return mcats[0]
        except (OSError, ValueError):
            pass
    return None


def legacy_delivery_path(
    pdir: Path,
    out_dir: Path,
    projects_dir: Path = DEFAULT_PROJECTS_DIR,
    category_ids: Optional[Set[str]] = None,
) -> Path:
    """Return the out/<group>/<slug>.mp4 (or out/<slug>.mp4) path for legacy shell builds."""
    cats = category_ids if category_ids is not None else load_category_ids()
    cat = project_category(pdir, projects_dir, cats)
    mod = project_module(pdir, projects_dir)
    group = mod or cat
    parts = _relative_parts(pdir, projects_dir)
    if is_series_grouped(pdir, projects_dir, cats):
        slug = pdir.name
    elif parts and len(parts) == 4 and is_series_dir(projects_dir / parts[0] / parts[1], projects_dir, cats):
        slug = parts[2]
    elif cat and parts and len(parts) == 3 and parts[0] == cat and not is_series_dir(projects_dir / parts[0] / parts[1], projects_dir, cats):
        slug = parts[1]
    else:
        slug = pdir.name
    return (out_dir / group / f"{slug}.mp4") if group else (out_dir / f"{slug}.mp4")
