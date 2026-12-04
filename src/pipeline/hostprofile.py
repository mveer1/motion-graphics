"""Hardware profile detection and dual-device (8 GB / 16 GB) runtime helpers.

Keeps compositions portable across the constrained 8 GB Apple Silicon host and the
16 GB Apple Silicon host defined in ``specs/host-profiles.json`` while allowing the
16 GB host to use HyperFrames' multi-worker auto-mode unless clamped via
``MOTION_LAB_HOST_PROFILE=8gb`` or ``--low-memory-mode``.
"""
from __future__ import annotations

import argparse
import ctypes
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from importlib import util as import_util
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parents[2]
SPEC_PATH = ROOT / "specs" / "host-profiles.json"
ENV_VAR = "MOTION_LAB_HOST_PROFILE"

_PROFILE_ALIASES = {
    "8": "apple-silicon-8gb",
    "8gb": "apple-silicon-8gb",
    "apple-silicon-8gb": "apple-silicon-8gb",
    "16": "apple-silicon-16gb",
    "16gb": "apple-silicon-16gb",
    "apple-silicon-16gb": "apple-silicon-16gb",
}

_DEFAULT_SPEC: Dict[str, Any] = {
    "version": "1.0",
    "selection": {"env_var": ENV_VAR, "auto_threshold_gb": 12.0},
    "portability_invariants": {
        "heavy_lock": "heavy",
        "per_worker_chrome_budget_gb": 1.5,
        "render_segments_above_sec": 180,
        "render_segment_sec": 90,
        "default_fps": 30,
        "default_warn_above_pixels": 1920 * 1080,
        "hard_cap_pixels": 3840 * 2160,
        "blender_default_poly_budget": 1000000,
    },
    "profiles": {
        "apple-silicon-8gb": {
            "label": "8 GB Apple Silicon",
            "nominal_ram_gb": 8,
            "hyperframes_low_memory_mode": True,
            "heavy_reserve_gb": 1.5,
            "kokoro_rss_approx_gb": 1.4,
            "render_rss_approx_gb": 0.8,
            "default_tts": {
                "provider": "voicestudio",
                "engine": "mlx-audio",
                "model_id": "kokoro",
                "model_repo": "mlx-community/Kokoro-82M-bf16",
                "voice_mode": "preset_voice",
                "default_voice": "am_michael",
                "default_profile_id": None,
                "default_effect_preset": "broadcast",
                "fallback_provider": "kokoro",
                "fallback_voice": "am_michael",
                "sample_rate": 24000,
            },
        },
        "apple-silicon-16gb": {
            "label": "16 GB Apple Silicon",
            "nominal_ram_gb": 16,
            "hyperframes_low_memory_mode": False,
            "heavy_reserve_gb": 2.0,
            "kokoro_rss_approx_gb": 1.7,
            "render_rss_approx_gb": 2.4,
            "default_tts": {
                "provider": "voicestudio",
                "engine": "mlx-audio",
                "model_id": "voxcpm2",
                "model_repo": "mlx-community/VoxCPM2-8bit",
                "voice_mode": "profile_or_instruct",
                "default_voice": "am_michael",
                "default_profile_id": "demo0001",
                "default_effect_preset": "broadcast",
                "fallback_provider": "kokoro",
                "fallback_voice": "am_michael",
                "sample_rate": 24000,
                "tts_rss_approx_gb": 3.3,
            },
        },
    },
}


def load_spec(spec_path: Optional[Path] = None) -> Dict[str, Any]:
    """Load ``specs/host-profiles.json`` with an inline fallback."""
    path = spec_path or SPEC_PATH
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return _DEFAULT_SPEC


def _run_sysctl(key: str) -> Optional[str]:
    if sys.platform != "darwin":
        return None
    try:
        out = subprocess.run(["sysctl", "-n", key], capture_output=True, text=True, check=True, timeout=3)
    except Exception:
        return None
    return out.stdout.strip() or None


def total_memory_gb() -> Optional[float]:
    """Return physical RAM in GiB (bytes / 1024**3), or None if unreadable."""
    if sys.platform == "darwin":
        raw = _run_sysctl("hw.memsize")
        if raw and raw.isdigit():
            return int(raw) / (1024 ** 3)
    if os.name == "nt":
        class _MEMORYSTATUSEX(ctypes.Structure):
            _fields_ = [
                ("dwLength", ctypes.c_ulong),
                ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong),
                ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong),
                ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong),
                ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
            ]
        stat = _MEMORYSTATUSEX()
        stat.dwLength = ctypes.sizeof(stat)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat)):  # type: ignore[attr-defined]
            return stat.ullTotalPhys / (1024 ** 3)
    meminfo = Path("/proc/meminfo")
    if meminfo.exists():
        m = re.search(r"^MemTotal:\s+(\d+)\s+kB", meminfo.read_text(encoding="utf-8"), re.M)
        if m:
            return int(m.group(1)) / (1024 ** 2)
    if hasattr(os, "sysconf"):
        try:
            pages = os.sysconf("SC_PHYS_PAGES")
            page_size = os.sysconf("SC_PAGE_SIZE")
            if isinstance(pages, int) and isinstance(page_size, int) and pages > 0 and page_size > 0:
                return (pages * page_size) / (1024 ** 3)
        except (ValueError, OSError):
            pass
    return None


def memory_available_gb() -> Optional[float]:
    """Return free + reclaimable memory in GiB (vm_stat on macOS, /proc/meminfo on Linux)."""
    if sys.platform == "darwin":
        try:
            out = subprocess.run(["vm_stat"], capture_output=True, text=True, check=True, timeout=3).stdout
        except Exception:
            return None
        m = re.search(r"page size of (\d+) bytes", out)
        page = int(m.group(1)) if m else 16384
        pages = 0
        for key in ("Pages free", "Pages inactive", "Pages speculative"):
            k = re.search(rf"^{key}:\s+(\d+)\.", out, re.M)
            if k:
                pages += int(k.group(1))
        return pages * page / (1024 ** 3)
    meminfo = Path("/proc/meminfo")
    if meminfo.exists():
        m = re.search(r"^MemAvailable:\s+(\d+)\s+kB", meminfo.read_text(encoding="utf-8"), re.M)
        if m:
            return int(m.group(1)) / (1024 ** 2)
    return None


def chip_name() -> Optional[str]:
    """Return CPU / Apple Silicon brand string where available."""
    return _run_sysctl("machdep.cpu.brand_string") or platform.processor() or platform.machine() or None


def normalize_profile_id(value: Optional[str]) -> Optional[str]:
    """Map aliases ('8gb', '16gb', 'apple-silicon-8gb', etc.) to canonical profile ids."""
    if value is None:
        return None
    cleaned = value.strip().lower()
    if not cleaned or cleaned == "auto":
        return None
    if cleaned not in _PROFILE_ALIASES:
        valid = ", ".join(["auto", *sorted(_PROFILE_ALIASES)])
        raise ValueError(f"Unknown host profile {value!r}; expected one of: {valid}")
    return _PROFILE_ALIASES[cleaned]


def resolve_host_profile(
    override: Optional[str] = None,
    *,
    total_gb: Optional[float] = None,
    spec: Optional[Dict[str, Any]] = None,
    include_live: bool = False,
) -> Dict[str, Any]:
    """Resolve the active hardware profile and portability thresholds for this host."""
    data = spec or load_spec()
    selection = data.get("selection", {})
    threshold = float(selection.get("auto_threshold_gb", 12.0))
    invariants = data.get("portability_invariants", {})
    profiles = data.get("profiles", {})

    raw_override = override if override is not None else os.environ.get(ENV_VAR)
    source = "detected"
    profile_id: Optional[str] = None
    if raw_override is not None and raw_override.strip():
        try:
            profile_id = normalize_profile_id(raw_override)
            if profile_id is not None:
                source = f"override:{raw_override.strip()}"
        except ValueError as exc:
            if override is not None:
                raise
            print(f"[hostprofile] warning: {exc}; falling back to auto-detection", file=sys.stderr)

    detected_gb = total_gb if total_gb is not None else total_memory_gb()
    if profile_id is None:
        if detected_gb is None:
            profile_id = "apple-silicon-8gb"
            source = "fallback"
        elif detected_gb <= threshold:
            profile_id = "apple-silicon-8gb"
        else:
            profile_id = "apple-silicon-16gb"

    entry = profiles.get(profile_id) or profiles["apple-silicon-8gb"]
    fallback_entry = _DEFAULT_SPEC["profiles"].get(profile_id, _DEFAULT_SPEC["profiles"]["apple-silicon-8gb"])
    default_tts = dict(entry.get("default_tts") or fallback_entry.get("default_tts") or {})
    result: Dict[str, Any] = {
        "id": profile_id,
        "label": entry["label"],
        "nominal_ram_gb": int(entry["nominal_ram_gb"]),
        "total_ram_gb": round(detected_gb, 2) if detected_gb is not None else None,
        "hyperframes_low_memory_mode": bool(entry["hyperframes_low_memory_mode"]),
        "heavy_reserve_gb": float(entry["heavy_reserve_gb"]),
        "kokoro_rss_approx_gb": float(entry["kokoro_rss_approx_gb"]),
        "render_rss_approx_gb": float(entry["render_rss_approx_gb"]),
        "default_tts": default_tts,
        "heavy_lock": str(invariants.get("heavy_lock", "heavy")),
        "per_worker_chrome_budget_gb": float(invariants.get("per_worker_chrome_budget_gb", 1.5)),
        "portability_warn_above_pixels": int(invariants.get("default_warn_above_pixels", 1920 * 1080)),
        "hard_cap_pixels": int(invariants.get("hard_cap_pixels", 3840 * 2160)),
        "source": source,
    }
    if include_live:
        avail = memory_available_gb()
        result["available_ram_gb"] = round(avail, 2) if avail is not None else None
        result["chip"] = chip_name()
        result["cpu_cores"] = os.cpu_count()
        result["os"] = f"{platform.system()} {platform.mac_ver()[0] or platform.release()}"
    return result


def hyperframes_render_flags(
    low_memory: Optional[bool] = None,
    profile: Optional[Dict[str, Any]] = None,
) -> List[str]:
    """Return HyperFrames CLI flags appropriate for the resolved host profile."""
    if low_memory is True:
        return ["--low-memory-mode"]
    if low_memory is False:
        return []
    prof = profile or resolve_host_profile()
    return ["--low-memory-mode"] if prof.get("hyperframes_low_memory_mode", True) else []


def default_tts_config(
    override: Optional[str] = None,
    *,
    profile: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Return the default VoiceStudio + fallback TTS configuration for the resolved host profile."""
    prof = profile or resolve_host_profile(override)
    cfg = dict(prof.get("default_tts") or {})
    cfg["host_profile"] = prof["id"]
    return cfg


def _cmd_version(path: str, *args: str) -> Optional[str]:
    try:
        res = subprocess.run([path, *args], capture_output=True, text=True, timeout=5)
    except Exception:
        return None
    out = (res.stdout or res.stderr or "").strip().splitlines()
    return out[0][:120] if out else None


def _probe_blender() -> Dict[str, Any]:
    candidates: List[Path] = []
    for var in ("MOTION_LAB_BLENDER", "BLENDER_BIN"):
        if os.environ.get(var):
            candidates.append(Path(os.environ[var]))
    on_path = shutil.which("blender")
    if on_path:
        candidates.append(Path(on_path))
    blocked = False
    system = platform.system()
    try:
        if system == "Darwin":
            candidates += sorted((Path.home() / "Applications").glob("Blender*.app/Contents/MacOS/Blender"), reverse=True)
            candidates.append(Path("/Applications/Blender.app/Contents/MacOS/Blender"))
        elif system == "Windows":
            candidates += sorted((Path.home() / "AppData/Local/MotionLab/tools/blender").glob("blender-*/blender.exe"), reverse=True)
        else:
            candidates += sorted((Path.home() / ".local/share/motionlab/blender").glob("blender-*/blender"), reverse=True)
    except PermissionError:
        blocked = True
    for cand in candidates:
        try:
            if cand.is_file():
                return {"present": True, "path": str(cand), "version": _cmd_version(str(cand), "--version")}
        except PermissionError:
            blocked = True
    return {"present": False, "path": None, "version": None, "status": "permission-denied" if blocked else "missing"}


_PY_PACKAGES = (
    "jsonschema", "kokoro", "misaki", "torch", "spacy", "en_core_web_sm",
    "playwright", "PIL", "soundfile", "onnxruntime", "earshot",
)


def _probe_python(exe: Path) -> Dict[str, Any]:
    resolved = os.path.abspath(str(exe))
    same = resolved == os.path.abspath(sys.executable)
    if same:
        mods = {name: (import_util.find_spec(name) is not None) for name in _PY_PACKAGES}
        return {"executable": resolved, "version": platform.python_version(), "modules": mods}
    probe = (
        "import importlib.util, json, platform; "
        f"mods = {list(_PY_PACKAGES)!r}; "
        "print(json.dumps({'version': platform.python_version(), "
        "'modules': {m: (importlib.util.find_spec(m) is not None) for m in mods}}))"
    )
    try:
        res = subprocess.run([resolved, "-c", probe], capture_output=True, text=True, timeout=10, check=True)
        payload = json.loads(res.stdout)
        return {"executable": resolved, "version": payload["version"], "modules": payload["modules"]}
    except Exception as exc:
        return {"executable": resolved, "version": None, "modules": {}, "error": str(exc)[:120]}


def _has_dir_entries(path: Path) -> Dict[str, Any]:
    try:
        exists = path.exists() and any(path.iterdir())
        return {"present": bool(exists), "path": str(path)}
    except PermissionError:
        return {"present": False, "path": str(path), "status": "permission-denied"}


def collect_doctor_report(repo_root: Optional[Path] = None) -> Dict[str, Any]:
    """Collect host profile, toolchain, Python environment, cache, and baseline status."""
    root = (repo_root or ROOT).resolve()
    host = resolve_host_profile(include_live=True)
    host["hyperframes_flags"] = hyperframes_render_flags(profile=host)
    host["disk_free_gb"] = round(shutil.disk_usage(root).free / (1024 ** 3), 1)
    host["hostname"] = platform.node()

    ver_flags = {
        "hyperframes": ("--version",),
        "ffmpeg": ("-version",),
        "ffprobe": ("-version",),
        "node": ("--version",),
        "npm": ("--version",),
        "whisper-cli": ("--version",),
        "espeak-ng": ("--version",),
        "git": ("--version",),
    }
    tools: Dict[str, Any] = {}
    for name, flags in ver_flags.items():
        path = shutil.which(name)
        tools[name] = {"present": bool(path), "path": path, "version": _cmd_version(path, *flags) if path else None}
    tools["blender"] = _probe_blender()

    pythons: Dict[str, Any] = {}
    candidates = [("current", Path(sys.executable))]
    venv_py = root / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if venv_py.exists():
        candidates.append(("venv", venv_py))
    for py12 in (shutil.which("python3.12"), "/opt/homebrew/bin/python3.12"):
        if py12 and Path(py12).exists():
            candidates.append(("python3.12", Path(py12)))
    seen: set[str] = set()
    for label, p in candidates:
        key = os.path.abspath(str(p))
        if key in seen:
            continue
        seen.add(key)
        pythons[label] = _probe_python(p)

    pw_root = (
        Path.home() / "Library/Caches/ms-playwright"
        if sys.platform == "darwin"
        else Path(os.environ.get("LOCALAPPDATA", Path.home() / ".cache")) / "ms-playwright"
    )
    caches = {
        "hyperframes_chrome": _has_dir_entries(Path.home() / ".cache/hyperframes/chrome"),
        "puppeteer_chrome": _has_dir_entries(Path.home() / ".cache/puppeteer"),
        "playwright_browsers": _has_dir_entries(pw_root),
        "tools_earshot": {"present": (root / "tools/earshot/pyproject.toml").exists(), "path": str(root / "tools/earshot")},
        "tools_clipwing_skills": _has_dir_entries(root / "tools/clipwing-skills"),
        "real_sfx_uisfx": {"present": (root / ".claude/skills/real-sfx/vendor/node_modules/uisfx").exists(), "path": str(root / ".claude/skills/real-sfx/vendor/node_modules/uisfx")},
    }
    core_tools = all(tools[t]["present"] for t in ("hyperframes", "ffmpeg", "ffprobe", "node"))
    has_schema = any(info.get("modules", {}).get("jsonschema") for info in pythons.values())
    spec = load_spec()
    return {
        "host": host,
        "tools": tools,
        "python": pythons,
        "caches": caches,
        "baselines": list((spec.get("profiles") or {}).keys()),
        "core_ready": bool(core_tools and has_schema),
    }


def run_doctor(repo_root: Optional[Path] = None, *, json_out: bool = False, strict: bool = False) -> int:
    """Print hardware baseline + dependency readiness report."""
    report = collect_doctor_report(repo_root)
    if json_out:
        print(json.dumps(report, indent=2))
        return 0 if (report["core_ready"] or not strict) else 1
    h = report["host"]
    ram = f"{h['total_ram_gb']:.1f} GB" if h["total_ram_gb"] is not None else "unknown RAM"
    avail = f"{h['available_ram_gb']:.1f} GB avail" if h.get("available_ram_gb") is not None else "avail n/a"
    flags = " ".join(h["hyperframes_flags"]) or "auto workers (RAM > 8 GB)"
    print(f"Host:    {h.get('chip') or 'unknown'} | {h.get('os')} | {ram} ({avail}) | {h['disk_free_gb']:.1f} GB disk free")
    print(f"Profile: {h['id']} ({h['label']}, source={h['source']}) | reserve {h['heavy_reserve_gb']:.1f} GB | hyperframes: {flags}")
    tts_cfg = h.get("default_tts") or {}
    if tts_cfg:
        print(
            f"TTS def: {tts_cfg.get('provider', 'voicestudio')} {tts_cfg.get('engine', 'mlx-audio')}/{tts_cfg.get('model_id', 'kokoro')} "
            f"(fallback: {tts_cfg.get('fallback_provider', 'kokoro')} {tts_cfg.get('fallback_voice', 'am_michael')})"
        )
    print("\nSystem tools:")
    for name, info in report["tools"].items():
        mark = "ok" if info["present"] else info.get("status", "MISSING")
        detail = info.get("version") or info.get("path") or ""
        print(f"  [{mark:<17}] {name:<12} {detail}")
    print("\nPython environments:")
    for label, info in report["python"].items():
        mods = info.get("modules", {})
        ok_list = [k for k, v in mods.items() if v]
        miss_list = [k for k, v in mods.items() if not v]
        print(f"  {label:<10} ({info.get('version') or '?'}) {info['executable']}")
        print(f"    present: {', '.join(ok_list) or 'none'}")
        if miss_list:
            print(f"    missing: {', '.join(miss_list)}")
    print("\nCaches & workspace subcomponents:")
    for name, info in report["caches"].items():
        mark = "ok" if info["present"] else info.get("status", "missing")
        print(f"  [{mark:<17}] {name:<22} {info['path']}")
    return 0 if (report["core_ready"] or not strict) else 1


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Inspect the active Motion Lab hardware profile (8 GB vs 16 GB).")
    ap.add_argument("--profile", help=f"Override auto-detection (aliases: 8gb, 16gb, auto; env: {ENV_VAR})")
    ap.add_argument("--flags", action="store_true", help="Print space-separated HyperFrames render flags and exit")
    ap.add_argument("--doctor", action="store_true", help="Run full dual-device host & dependency diagnostic")
    ap.add_argument("--strict", action="store_true", help="With --doctor, exit 1 if core render tools are missing")
    ap.add_argument("--json", action="store_true", help="Print resolved profile or doctor report as JSON")
    args = ap.parse_args(argv)
    if args.doctor:
        return run_doctor(json_out=args.json, strict=args.strict)
    prof = resolve_host_profile(args.profile, include_live=not args.flags)
    if args.flags:
        print(" ".join(hyperframes_render_flags(profile=prof)))
        return 0
    if args.json:
        print(json.dumps(prof, indent=2))
        return 0
    ram = f"{prof['total_ram_gb']:.1f} GB" if prof["total_ram_gb"] is not None else "unknown RAM"
    avail = f"{prof['available_ram_gb']:.1f} GB avail" if prof.get("available_ram_gb") is not None else "avail n/a"
    flags = " ".join(hyperframes_render_flags(profile=prof)) or "(auto workers)"
    print(f"{prof['id']} ({prof['label']}, {ram}, {avail}, source={prof['source']}) -> hyperframes {flags}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
