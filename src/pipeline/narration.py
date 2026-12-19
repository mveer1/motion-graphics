"""Is a project's narration audio current with its script, voice preset, and device config?

audio/timeline.json is the record: scripts/build-audio.py writes the voice, speed, pause, provider,
model, preset and every scene's text into it, so comparing it with src/narration.json and the
requested settings says whether narration-full.wav was made from what the project now asks for.
No numpy, Kokoro, or network calls here, so studio.py validate can import and run it offline.

    req = resolve_request(pdir, speed=1.15, voice="am_michael")
    state, reasons = narration_state(pdir, req)   # missing | unknown | current | stale
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parents[2]
VOICE_PRESETS_PATH = REPO_ROOT / "specs" / "voice-presets.json"

DEFAULT_VOICE = "am_michael"
DEFAULT_SPEED = 1.15
DEFAULT_PAUSE = 0.5
DEFAULT_PRESET = "technical-explainer"

_MODEL_REPOS = {
    "kokoro": "mlx-community/Kokoro-82M-bf16",
    "voxcpm2": "mlx-community/VoxCPM2-8bit",
}


def _load(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _safe_load(path: Path) -> Dict[str, Any]:
    if not path.exists():
        return {}
    try:
        data = _load(path)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def load_voice_presets(spec_path: Path = VOICE_PRESETS_PATH) -> Dict[str, Any]:
    """Load specs/voice-presets.json with a minimal fallback."""
    data = _safe_load(spec_path)
    if data:
        return data
    return {
        "default_preset": DEFAULT_PRESET,
        "presets": {
            DEFAULT_PRESET: {
                "speed": DEFAULT_SPEED,
                "inter_scene_pause_sec": DEFAULT_PAUSE,
                "paragraph_gap_ms": 300,
                "effect_preset": "broadcast",
                "kokoro_voice": DEFAULT_VOICE,
                "voxcpm2": {"profile_id": "demo0001", "instruct": "male, middle-aged, moderate pitch, american accent"},
                "fallback": {"voice": DEFAULT_VOICE, "smart_preset": DEFAULT_PRESET},
            }
        },
        "category_defaults": {},
        "style_template_defaults": {},
    }


def _host_tts_defaults(host_profile_override: Optional[str] = None) -> Dict[str, Any]:
    pipeline_dir = str(Path(__file__).resolve().parent)
    added_pipeline_dir = False
    try:
        try:
            from . import hostprofile
        except ImportError:
            if pipeline_dir not in sys.path:
                sys.path.insert(0, pipeline_dir)
                added_pipeline_dir = True
            import hostprofile
        return hostprofile.default_tts_config(host_profile_override)
    except Exception:
        return {
            "host_profile": "apple-silicon-8gb",
            "provider": "voicestudio",
            "engine": "mlx-audio",
            "model_id": "kokoro",
            "model_repo": "mlx-community/Kokoro-82M-bf16",
            "voice_mode": "preset_voice",
            "default_voice": DEFAULT_VOICE,
            "default_profile_id": None,
            "default_effect_preset": "broadcast",
            "fallback_provider": "kokoro",
            "fallback_voice": DEFAULT_VOICE,
            "sample_rate": 24000,
        }
    finally:
        # Remove src/pipeline from sys.path so src/pipeline/segments.py never shadows PyPI `segments` (kokoro/misaki).
        if added_pipeline_dir:
            sys.path[:] = [p for p in sys.path if p != pipeline_dir]


def load_scenes(pdir: Path) -> List[Dict[str, Any]]:
    """[{id, title, text, ...}] from src/narration.json, else research.json's scene_blueprint (legacy)."""
    narration = pdir / "src" / "narration.json"
    if narration.exists():
        scenes = _load(narration).get("scenes", [])
    else:
        research = pdir / "research.json"
        blueprint = _load(research).get("scene_blueprint", []) if research.exists() else []
        scenes = [
            {"id": sb["scene_id"], "title": sb["title"], "text": sb.get("pedagogical_objective", "")}
            for sb in blueprint
        ]
    out: List[Dict[str, Any]] = []
    for i, sc in enumerate(scenes):
        scene: Dict[str, Any] = {
            "id": sc.get("id", f"s{i + 1}"),
            "title": sc.get("title", f"Scene {i + 1}"),
            "text": sc.get("text", ""),
        }
        if sc.get("tts_text") is not None:
            scene["tts_text"] = sc["tts_text"]
        if sc.get("preset") is not None:
            scene["preset"] = sc["preset"]
        if sc.get("speed") is not None:       # optional per-scene pace: slow the turn, quicken the recap
            scene["speed"] = float(sc["speed"])
        out.append(scene)
    return out


def scene_tts_text(scene: Dict[str, Any]) -> str:
    """Text passed to TTS synthesis for a scene (tts_text when supplied, else display text)."""
    return str(scene.get("tts_text") or scene.get("text") or "")


def scene_speed(scene: Dict[str, Any], req: Dict[str, Any]) -> float:
    """The speed a scene is spoken at: its own `speed` in src/narration.json, else the film's."""
    return float(scene["speed"]) if scene.get("speed") is not None else float(req["speed"])


def prosody_label(prosody: Optional[str] = None, preset: Optional[str] = None) -> str:
    """'raw', or 'smart:<preset>' for kokoro-smart-tts-skill synthesis (default preset technical-explainer)."""
    return f"smart:{preset or DEFAULT_PRESET}" if prosody == "smart" else "raw"


def resolve_preset_id(
    pdir: Path,
    *,
    voice_preset: Optional[str] = None,
    prosody_preset: Optional[str] = None,
    project: Optional[Dict[str, Any]] = None,
    brief: Optional[Dict[str, Any]] = None,
    spec: Optional[Dict[str, Any]] = None,
) -> Tuple[str, Dict[str, Any], str]:
    """Resolve (preset_id, preset_cfg, source_label) from explicit args, project.json, style_template, or brief."""
    vp_spec = spec or load_voice_presets()
    presets = vp_spec.get("presets", {})
    proj = project if project is not None else _safe_load(pdir / "project.json")
    brf = brief if brief is not None else _safe_load(pdir / "brief.json")
    audio = proj.get("audio") or {}

    def _lookup(pid: Optional[str], src: str) -> Optional[Tuple[str, Dict[str, Any], str]]:
        if not pid:
            return None
        if pid in presets:
            return pid, presets[pid], src
        if pid in {"warm", "cinematic", "dynamic"} and "mythic" in presets:
            return "mythic", presets["mythic"], f"{src}:{pid}"
        return None

    for candidate, src in (
        (voice_preset, "cli:voice_preset"),
        (audio.get("voice_preset"), "project:voice_preset"),
        (prosody_preset, "cli:prosody_preset"),
        (audio.get("prosody_preset"), "project:prosody_preset"),
    ):
        found = _lookup(candidate, src)
        if found:
            return found

    stpl_id = (proj.get("style_template") or {}).get("id")
    cat_defaults = vp_spec.get("category_defaults", {})
    stpl_defaults = vp_spec.get("style_template_defaults", {})
    if stpl_id and stpl_id in stpl_defaults:
        found = _lookup(stpl_defaults[stpl_id], f"style_template:{stpl_id}")
        if found:
            return found

    cats = brf.get("categories") or []
    if cats:
        found = _lookup(cat_defaults.get(cats[0]), f"category:{cats[0]}")
        if found:
            return found

    fallback_id = vp_spec.get("default_preset", DEFAULT_PRESET)
    return fallback_id, presets.get(fallback_id, {}), "default"


def resolve_request(
    pdir: Path,
    speed: Optional[float] = None,
    voice: Optional[str] = None,
    pause: Optional[float] = None,
    prosody: Optional[str] = None,
    preset: Optional[str] = None,
    *,
    provider: Optional[str] = None,
    model: Optional[str] = None,
    voice_preset: Optional[str] = None,
    profile_id: Optional[str] = None,
    instruct: Optional[str] = None,
    effect_preset: Optional[str] = None,
    fallback_voice: Optional[str] = None,
    allow_fallback: Optional[bool] = None,
    host_profile_override: Optional[str] = None,
) -> Dict[str, Any]:
    """Resolve narration, VoiceStudio device defaults, preset settings, and Kokoro fallback policy."""
    project = _safe_load(pdir / "project.json")
    brief = _safe_load(pdir / "brief.json")
    research = _safe_load(pdir / "research.json")
    narr_doc = _safe_load(pdir / "src" / "narration.json")

    proj_audio = project.get("audio") or {}
    acoustic = research.get("acoustic_guidance") or {}
    vp_spec = load_voice_presets()
    host_tts = _host_tts_defaults(host_profile_override)

    eff_prosody = prosody if prosody is not None else proj_audio.get("prosody")
    eff_prosody_preset = preset if preset is not None else proj_audio.get("prosody_preset")
    preset_id, preset_cfg, preset_source = resolve_preset_id(
        pdir,
        voice_preset=voice_preset,
        prosody_preset=eff_prosody_preset,
        project=project,
        brief=brief,
        spec=vp_spec,
    )

    explicit_provider = provider if provider is not None else proj_audio.get("provider")
    raw_provider = (explicit_provider or "auto").strip().lower()
    resolved_provider = host_tts.get("provider", "voicestudio") if raw_provider == "auto" else raw_provider

    explicit_model = model if model is not None else proj_audio.get("model")
    resolved_model = explicit_model or host_tts.get("model_id", "kokoro")
    resolved_repo = _MODEL_REPOS.get(resolved_model) or (
        host_tts.get("model_repo") if resolved_model == host_tts.get("model_id") else resolved_model
    )

    # Logical / Kokoro voice: CLI -> project.json -> research acoustic_guidance -> src/narration.json -> preset -> host default
    resolved_voice = (
        voice
        or proj_audio.get("voice")
        or acoustic.get("recommended_voice")
        or narr_doc.get("voice")
        or preset_cfg.get("kokoro_voice")
        or host_tts.get("default_voice")
        or DEFAULT_VOICE
    )

    # Fallback Kokoro voice (used if VoiceStudio is unavailable)
    fb_cfg = preset_cfg.get("fallback") or {}
    resolved_fallback_voice = (
        fallback_voice
        or proj_audio.get("fallback_voice")
        or (voice if voice else None)
        or (proj_audio.get("voice") if proj_audio.get("voice") and proj_audio.get("voice") != "am_adam" else None)
        or fb_cfg.get("voice")
        or host_tts.get("fallback_voice")
        or DEFAULT_VOICE
    )

    # VoxCPM2 voice conditioning: explicit CLI/project overrides preset; instruct without profile_id avoids overriding design prompt
    vox_cfg = preset_cfg.get("voxcpm2") or {}
    explicit_instruct = instruct if instruct is not None else proj_audio.get("instruct")
    explicit_profile = profile_id if profile_id is not None else proj_audio.get("profile_id")
    if explicit_profile is not None:
        resolved_profile_id: Optional[str] = explicit_profile or None
    elif explicit_instruct is not None:
        resolved_profile_id = None
    else:
        resolved_profile_id = vox_cfg.get("profile_id")

    resolved_instruct = explicit_instruct if explicit_instruct is not None else vox_cfg.get("instruct")
    if resolved_model == "voxcpm2" and not resolved_profile_id and not resolved_instruct:
        resolved_profile_id = host_tts.get("default_profile_id")

    resolved_effect = (
        effect_preset
        or proj_audio.get("effect_preset")
        or preset_cfg.get("effect_preset")
        or host_tts.get("default_effect_preset")
        or "broadcast"
    )

    raw_speed = (
        speed
        if speed is not None
        else proj_audio.get("speed")
        if proj_audio.get("speed") is not None
        else acoustic.get("speech_rate")
        if acoustic.get("speech_rate") is not None
        else narr_doc.get("speed")
        if narr_doc.get("speed") is not None
        else DEFAULT_SPEED
    )
    raw_pause = (
        pause
        if pause is not None
        else acoustic.get("inter_scene_pause_sec")
        if acoustic.get("inter_scene_pause_sec") is not None
        else preset_cfg.get("inter_scene_pause_sec", DEFAULT_PAUSE)
    )

    if allow_fallback is not None:
        eff_allow_fallback = bool(allow_fallback)
    elif "allow_fallback" in proj_audio:
        eff_allow_fallback = bool(proj_audio["allow_fallback"])
    else:
        eff_allow_fallback = True

    smart_preset = eff_prosody_preset or fb_cfg.get("smart_preset") or (preset_id if preset_id in {"technical-explainer", "documentary", "conversational", "storytelling", "energetic"} else DEFAULT_PRESET)

    return {
        "voice": resolved_voice,
        "speed": float(raw_speed),
        "pause": float(raw_pause),
        "prosody": prosody_label(eff_prosody, smart_preset),
        "voice_preset": preset_id,
        "preset_source": preset_source,
        "provider": resolved_provider,
        "explicit_provider": explicit_provider,
        "engine": host_tts.get("engine", "mlx-audio"),
        "model_id": resolved_model,
        "explicit_model": explicit_model,
        "model_repo": resolved_repo,
        "profile_id": resolved_profile_id,
        "explicit_profile_id": explicit_profile,
        "instruct": resolved_instruct,
        "explicit_instruct": explicit_instruct,
        "effect_preset": resolved_effect,
        "explicit_effect_preset": effect_preset or proj_audio.get("effect_preset"),
        "paragraph_gap_ms": int(preset_cfg.get("paragraph_gap_ms", 300)),
        "fallback_provider": host_tts.get("fallback_provider", "kokoro"),
        "fallback_voice": resolved_fallback_voice,
        "allow_fallback": eff_allow_fallback,
        "host_profile": host_tts.get("host_profile", "apple-silicon-8gb"),
        "scenes": load_scenes(pdir),
    }


def engine_label() -> str:
    """'kokoro <version>' without importing kokoro (loading it costs about 1.4 GB)."""
    try:
        from importlib.metadata import PackageNotFoundError, version
        return f"kokoro {version('kokoro')}"
    except PackageNotFoundError:
        return "kokoro unknown"


def voicestudio_engine_label(backend: str = "mlx-audio", model_id: str = "kokoro") -> str:
    """Canonical engine string recorded in audio/timeline.json for VoiceStudio synthesis."""
    return f"voicestudio:{backend}:{model_id}"


def scene_matches(
    old: Dict[str, Any],
    scene: Dict[str, Any],
    timeline: Dict[str, Any],
    req: Dict[str, Any],
    engine: Optional[str] = None,
) -> bool:
    """True when a timeline scene was synthesised from this text with this voice, speed and (if recorded) engine.

    The engine check keeps one film in one voice: after a model/engine change an edit re-makes every scene, not one."""
    if engine and timeline.get("engine") and timeline["engine"] != engine:
        return False
    if timeline.get("prosody", "raw") != req.get("prosody", "raw"):
        return False
    if req.get("explicit_effect_preset") and timeline.get("effect_preset") and timeline["effect_preset"] != req["explicit_effect_preset"]:
        return False
    if req.get("explicit_profile_id") is not None and timeline.get("profile_id") != req.get("profile_id"):
        return False
    old_tts = old.get("tts_text") if old.get("tts_text") is not None else old.get("text")
    new_tts = scene_tts_text(scene)
    return (
        old.get("id") == scene["id"]
        and old.get("text") == scene["text"]
        and old_tts == new_tts
        and timeline.get("voice") == req["voice"]
        and _same(old.get("speed", timeline.get("speed")), scene_speed(scene, req))
    )


def _same(a: Any, b: Any) -> bool:
    try:
        return abs(float(a) - float(b)) < 1e-6
    except (TypeError, ValueError):
        return False


def narration_state(pdir: Path, req: Dict[str, Any]) -> Tuple[str, List[str]]:
    """('missing' | 'unknown' | 'current' | 'stale', reasons).

    'unknown' means narration-full.wav exists but timeline.json does not record what made it (an older format),
    so it cannot be checked and is reused."""
    if not (pdir / "audio" / "narration-full.wav").exists():
        return "missing", ["audio/narration-full.wav does not exist"]
    tl_path = pdir / "audio" / "timeline.json"
    try:
        timeline = _load(tl_path)
    except (OSError, ValueError):
        return "unknown", ["audio/timeline.json is missing or unreadable"]
    old = timeline.get("scenes") or []
    if timeline.get("voice") is None or timeline.get("speed") is None or any("text" not in s for s in old):
        return "unknown", ["audio/timeline.json does not record the voice, speed and text it was made from"]
    reasons = []
    if timeline["voice"] != req["voice"]:
        reasons.append(f"voice {timeline['voice']} -> {req['voice']}")
    if not _same(timeline["speed"], req["speed"]):
        reasons.append(f"speed {timeline['speed']} -> {req['speed']:g}")
    if timeline.get("pause_sec") is not None and not _same(timeline["pause_sec"], req["pause"]):
        reasons.append(f"pause {timeline['pause_sec']} -> {req['pause']:g}")
    if timeline.get("prosody", "raw") != req.get("prosody", "raw"):
        reasons.append(f"prosody {timeline.get('prosody', 'raw')} -> {req['prosody']}")
    if req.get("explicit_provider") and req["explicit_provider"] != "auto" and timeline.get("provider") and timeline["provider"] != req["explicit_provider"]:
        reasons.append(f"provider {timeline['provider']} -> {req['explicit_provider']}")
    if req.get("explicit_model") and timeline.get("model_id") and timeline["model_id"] != req["explicit_model"]:
        reasons.append(f"model {timeline['model_id']} -> {req['explicit_model']}")
    if req.get("explicit_effect_preset") and timeline.get("effect_preset") and timeline["effect_preset"] != req["explicit_effect_preset"]:
        reasons.append(f"effect_preset {timeline['effect_preset']} -> {req['explicit_effect_preset']}")
    if req.get("explicit_profile_id") is not None and timeline.get("profile_id") != req.get("profile_id"):
        reasons.append(f"profile_id {timeline.get('profile_id')} -> {req.get('profile_id')}")
    old_ids, new_ids = [s.get("id") for s in old], [s["id"] for s in req["scenes"]]
    if old_ids != new_ids:
        reasons.append(f"scenes {old_ids} -> {new_ids}")
    by_id = {s.get("id"): s for s in old}
    edited = []
    for s in req["scenes"]:
        if s["id"] not in by_id:
            continue
        prev = by_id[s["id"]]
        prev_tts = prev.get("tts_text") if prev.get("tts_text") is not None else prev.get("text")
        if prev.get("text") != s["text"] or prev_tts != scene_tts_text(s):
            edited.append(s["id"])
    if edited:
        reasons.append("text edited in " + ", ".join(edited))

    def own_pace(s_old, s_new):    # a scene with its own speed now or when it was made; a film-speed change is reported above
        had = s_old.get("speed") is not None and not _same(s_old["speed"], timeline["speed"])
        return had or s_new.get("speed") is not None

    repaced = [
        s["id"] for s in req["scenes"]
        if s["id"] in by_id and own_pace(by_id[s["id"]], s)
        and not _same(by_id[s["id"]].get("speed", timeline["speed"]), scene_speed(s, req))
    ]
    if repaced:
        reasons.append("scene speed changed in " + ", ".join(repaced))
    return ("stale" if reasons else "current"), reasons


def scene_shifts(old: Dict[str, Any], new: Dict[str, Any], tolerance: float) -> List[str]:
    """Scenes whose start or end moved by more than `tolerance` seconds between two timelines."""
    before = {s.get("id"): s for s in old.get("scenes") or []}
    shifts = []
    for s in new.get("scenes") or []:
        o = before.get(s["id"])
        if o is None:
            shifts.append(f"{s['id']} is new ({s['start_time_sec']:.2f}-{s['end_time_sec']:.2f} s)")
            continue
        ds = s["start_time_sec"] - o.get("start_time_sec", 0.0)
        de = s["end_time_sec"] - o.get("end_time_sec", o.get("start_time_sec", 0.0) + o.get("duration_sec", 0.0))
        if abs(ds) > tolerance or abs(de) > tolerance:
            shifts.append(f"{s['id']} start {ds:+.2f} s, end {de:+.2f} s")
    gone = [k for k in before if k not in {s["id"] for s in new.get("scenes") or []}]
    if gone:
        shifts.append("removed: " + ", ".join(gone))
    return shifts
