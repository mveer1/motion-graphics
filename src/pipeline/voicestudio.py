"""VoiceStudio local HTTP client, preset resolver, dynamic pacing engine, and 16/24/32-bit WAV stitcher."""
from __future__ import annotations

import json
import os
import re
import shutil
import struct
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Callable

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_SPEC_PATH = REPO_ROOT / "specs" / "voicestudio-storytelling-presets.json"
VOICE_PRESETS_PATH = REPO_ROOT / "specs" / "voice-presets.json"
DISABLED_ENV = "MOTION_LAB_DISABLE_VOICESTUDIO"

_INLINE_TAG_RE = re.compile(r"\[(pace|preset):([a-zA-Z_-]+)\]\s*")
_KOKORO_IPA_LINK_RE = re.compile(r"\[([^\[\]]+)\]\(/[^)]+/\)")
_VOICESTUDIO_PROTECT_RE = re.compile(
    r"(\[\[[^\]]+\]\]|\[(?:[^\]]+)\]\(/[^)]+/\)|\[/?(?:slow|fast|emphasis|spell|pace:[^\]]+|preset:[^\]]+)\]|\[pause[^\]]*\])",
    re.IGNORECASE,
)
_SPEAK_ALLCAPS = {
    "YOU", "ME", "DON", "OUT", "HELP", "TO", "NO", "PLEASE", "OF", "NOW", "THE", "MAN", "GET",
    "WANT", "HURT", "MOTHER", "BECAUSE", "SHE", "IS", "PROTECTING", "HER", "CHILD", "MERCY",
    "HAVE", "TAKEN", "CARE", "MY", "ANSWER", "OR", "ASSUME", "WORST", "LIE", "COME", "COWARD",
    "FIGHT", "LIKE", "WHY", "SHIP", "SPINELESS", "WIMP", "AND", "SHOW", "HOW", "FIGHTS", "HE",
    "KILLED",
}


def load_spec(spec_path: Path = DEFAULT_SPEC_PATH) -> dict[str, Any]:
    """Load storytelling presets, quality tiers, and phonetics lexicon."""
    return json.loads(Path(spec_path).read_text(encoding="utf-8"))


def load_voice_presets(spec_path: Path = VOICE_PRESETS_PATH) -> dict[str, Any]:
    """Load unified voice presets and device defaults (specs/voice-presets.json)."""
    return json.loads(Path(spec_path).read_text(encoding="utf-8"))


def resolve_base_url(spec: dict[str, Any] | None = None, override: str | None = None) -> str:
    """Resolve local VoiceStudio base URL from CLI override, env var, or spec default."""
    if override:
        return override.rstrip("/")
    data = spec or {}
    api = data.get("api") or data.get("voicestudio") or {}
    env_name = api.get("url_env", "VOICESTUDIO_URL")
    return (os.environ.get(env_name) or api.get("default_url", "http://127.0.0.1:3900")).rstrip("/")


def is_voicestudio_disabled() -> bool:
    """Return True when MOTION_LAB_DISABLE_VOICESTUDIO disables VoiceStudio calls (e.g. offline tests)."""
    return os.environ.get(DISABLED_ENV, "").strip().lower() in {"1", "true", "yes", "on"}


def resample_mono_f32(samples: np.ndarray, src_sr: int, dst_sr: int) -> np.ndarray:
    """Resample mono float32 audio cleanly with NumPy when an engine outputs e.g. 48 kHz instead of 24 kHz."""
    arr = np.asarray(samples, dtype=np.float32)
    if arr.size == 0 or src_sr == dst_sr or src_sr <= 0 or dst_sr <= 0:
        return arr
    new_len = max(1, int(round(arr.size * (float(dst_sr) / float(src_sr)))))
    old_x = np.linspace(0.0, 1.0, num=arr.size, endpoint=False)
    new_x = np.linspace(0.0, 1.0, num=new_len, endpoint=False)
    return np.interp(new_x, old_x, arr).astype(np.float32)


def _normalize_units_and_numbers(text: str, preset: str = "technical-explainer") -> str:
    """Normalize currency magnitudes ($2.4T), multipliers (3x), and units while keeping VoiceStudio tags intact."""
    smart_scripts = REPO_ROOT / ".claude" / "skills" / "kokoro-smart-tts-skill" / "scripts"
    if not smart_scripts.exists():
        return text
    import sys
    if str(smart_scripts) not in sys.path:
        sys.path.insert(0, str(smart_scripts))
    try:
        from preprocessor import (
            expand_abbreviations_and_initialisms,
            normalize_currencies_and_magnitudes,
            normalize_numbers_symbols,
        )
    except ImportError:
        return text

    protected: list[str] = []

    def _stash(m: re.Match) -> str:
        idx = len(protected)
        protected.append(m.group(0))
        return f"__VSTAG_{idx}__"

    safe = _VOICESTUDIO_PROTECT_RE.sub(_stash, text)
    safe = normalize_currencies_and_magnitudes(safe)
    safe = normalize_numbers_symbols(safe)
    safe = expand_abbreviations_and_initialisms(safe)
    for idx, orig in enumerate(protected):
        safe = safe.replace(f"__VSTAG_{idx}__", orig)
    return safe


def decode_wav_bytes(wav_bytes: bytes) -> tuple[np.ndarray, int]:
    """Decode mono/stereo 16-bit, 24-bit PCM or 32-bit IEEE float RIFF WAV into float32 mono."""
    if wav_bytes[:4] != b"RIFF" or wav_bytes[8:12] != b"WAVE":
        raise ValueError("Invalid RIFF/WAVE payload")
    pos = 12
    fmt_tag = channels = sample_rate = bits_per_sample = None
    pcm_data = b""
    while pos + 8 <= len(wav_bytes):
        chunk_id = wav_bytes[pos : pos + 4]
        chunk_size = struct.unpack_from("<I", wav_bytes, pos + 4)[0]
        body = wav_bytes[pos + 8 : pos + 8 + chunk_size]
        if chunk_id == b"fmt ":
            fmt_tag, channels, sample_rate, _, _, bits_per_sample = struct.unpack_from("<HHIIHH", body, 0)
            if fmt_tag == 0xFFFE and len(body) >= 40:
                fmt_tag = struct.unpack_from("<H", body, 24)[0]
        elif chunk_id == b"data":
            pcm_data = body
        pos += 8 + chunk_size + (chunk_size & 1)

    if fmt_tag is None or sample_rate is None or bits_per_sample is None or not pcm_data:
        raise ValueError("Missing fmt or data chunk in WAV payload")

    if fmt_tag == 3 and bits_per_sample == 32:
        arr = np.frombuffer(pcm_data, dtype="<f4").astype(np.float32)
    elif fmt_tag == 1 and bits_per_sample == 16:
        arr = (np.frombuffer(pcm_data, dtype="<i2").astype(np.float32)) / 32768.0
    elif fmt_tag == 1 and bits_per_sample == 32:
        arr = (np.frombuffer(pcm_data, dtype="<i4").astype(np.float32)) / 2147483648.0
    elif fmt_tag == 1 and bits_per_sample == 24:
        raw = np.frombuffer(pcm_data, dtype=np.uint8).reshape(-1, 3)
        signed = (
            raw[:, 0].astype(np.int32)
            | (raw[:, 1].astype(np.int32) << 8)
            | (raw[:, 2].astype(np.int32) << 16)
        )
        signed = np.where(signed & 0x800000, signed - 0x1000000, signed)
        arr = signed.astype(np.float32) / 8388608.0
    else:
        raise ValueError(f"Unsupported WAV format tag={fmt_tag} bits={bits_per_sample}")

    if channels and channels > 1:
        arr = arr.reshape(-1, channels).mean(axis=1)
    return arr, int(sample_rate)


def encode_wav_bytes(samples_f32: np.ndarray, sample_rate: int, wav_bits: str = "24", peak_ceiling_dbfs: float = -1.5) -> bytes:
    """Peak-protect and encode mono float32 audio as 16-bit, 24-bit PCM, or 32-bit IEEE float WAV."""
    arr = np.asarray(samples_f32, dtype=np.float32)
    if arr.size:
        peak = float(np.max(np.abs(arr)))
        ceiling = 10.0 ** (peak_ceiling_dbfs / 20.0)
        if peak > ceiling > 0.0:
            arr = arr * (ceiling / peak)

    if wav_bits == "16":
        fmt_tag, bps, body = 1, 16, np.clip(np.round(arr * 32767.0), -32768, 32767).astype("<i2").tobytes()
    elif wav_bits == "24":
        fmt_tag, bps = 1, 24
        scaled = np.clip(np.round(arr * 8388607.0), -8388608, 8388607).astype("<i4")
        raw = np.empty((scaled.size, 3), dtype=np.uint8)
        raw[:, 0] = scaled & 0xFF
        raw[:, 1] = (scaled >> 8) & 0xFF
        raw[:, 2] = (scaled >> 16) & 0xFF
        body = raw.tobytes()
    elif wav_bits == "32":
        fmt_tag, bps, body = 3, 32, np.clip(arr, -1.0, 1.0).astype("<f4").tobytes()
    else:
        raise ValueError(f"Unsupported wav_bits={wav_bits!r}; expected '16', '24', or '32'")

    channels = 1
    byte_rate = sample_rate * channels * (bps // 8)
    block_align = channels * (bps // 8)
    fmt_chunk = struct.pack("<4sIHHIIHH", b"fmt ", 16, fmt_tag, channels, sample_rate, byte_rate, block_align, bps)
    data_chunk = struct.pack("<4sI", b"data", len(body)) + body
    riff_size = 4 + len(fmt_chunk) + len(data_chunk)
    return struct.pack("<4sI4s", b"RIFF", riff_size, b"WAVE") + fmt_chunk + data_chunk


class IPACompiler:
    """Pre-compiled longest-first IPA pronouncer preserving possessive 's endings."""

    def __init__(self, lexicon: dict[str, str]):
        self.lexicon = dict(lexicon)
        if self.lexicon:
            keys = sorted(self.lexicon.keys(), key=len, reverse=True)
            self._re = re.compile(r"\b(" + "|".join(re.escape(k) for k in keys) + r")(?:'s)?\b")
        else:
            self._re = None

    def apply(self, text: str) -> str:
        if not self._re:
            return text

        def _sub(m: re.Match) -> str:
            full, base = m.group(0), m.group(1)
            ipa = self.lexicon[base]
            return f"[{full}](/{ipa}z/)" if full.endswith("'s") else f"[{base}](/{ipa}/)"

        return self._re.sub(_sub, text)


def prepare_tts_text(
    para: str,
    ipa: IPACompiler | None = None,
    *,
    model_id: str = "kokoro",
    normalize_units: bool = False,
    preset: str = "technical-explainer",
) -> tuple[str, dict[str, str]]:
    """Extract inline [pace:...] / [preset:...] tags and normalize text for Kokoro or VoxCPM2."""
    tags: dict[str, str] = {}

    def _capture(m: re.Match) -> str:
        tags[m.group(1).lower()] = m.group(2).lower()
        return ""

    s = _INLINE_TAG_RE.sub(_capture, para)
    if normalize_units:
        s = _normalize_units_and_numbers(s, preset=preset)
    s = s.replace('"', "").replace("“", "").replace("”", "")
    s = s.replace("’", "'").replace("‘", "")
    if s.strip() == "...to be continued.":
        s = "To be continued."
    s = s.replace("Thr...ee", "Three")
    s = re.sub(r"\bNooooo+\b", "No", s)
    s = re.sub(r"\bNOOOOO+\b", "no", s)
    s = re.sub(r"\bYeeesss+\b", "Yes", s)
    s = re.sub(r"\b([A-Za-z])'LL\b", r"\1'll", s)
    s = re.sub(r"\bDON'T\b", "don't", s)

    def _norm_caps(m: re.Match) -> str:
        w = m.group(0)
        if w in _SPEAK_ALLCAPS:
            return w.lower()
        if ipa and w.title() in ipa.lexicon:
            return w.title()
        return w.lower()

    s = re.sub(r"\b[A-Z]{2,}\b", _norm_caps, s)
    s = s.replace("—", ", ").replace("–", ", ").replace("…", "... ")
    s = re.sub(r"\s+", " ", s).strip()
    if model_id == "kokoro":
        if ipa:
            s = ipa.apply(s)
    else:
        # Non-Kokoro models (e.g. VoxCPM2) do not parse Misaki [Word](/ipa/) syntax.
        s = _KOKORO_IPA_LINK_RE.sub(r"\1", s)
    return s, tags


def _clamp_speed(val: float) -> float:
    return round(max(0.85, min(1.45, float(val))), 3)


def resolve_paragraph_style(
    clean_para: str,
    tags: dict[str, str],
    preset_cfg: dict[str, Any],
    *,
    is_heading: bool = False,
    speed_override: float | None = None,
    effect_override: str | None = None,
) -> dict[str, Any]:
    """Resolve effective (effect_preset, speed, paragraph_gap_ms, pause_after_s, gain_db) for a paragraph."""
    if preset_cfg.get("mode") != "dynamic":
        spd = _clamp_speed(speed_override if speed_override is not None else preset_cfg["speed"])
        return {
            "tier": preset_cfg.get("effect_preset", "warm"),
            "effect_preset": effect_override or preset_cfg["effect_preset"],
            "speed": spd,
            "paragraph_gap_ms": int(preset_cfg["paragraph_gap_ms"]),
            "pause_after_s": float(preset_cfg["chunk_pause_s"]),
            "gain_db": float(preset_cfg.get("gain_db", 0.0)),
        }

    tiers = preset_cfg["tiers"]
    cues = preset_cfg.get("cue_patterns", {})
    low = clean_para.lower()
    words = clean_para.split()

    pace = tags.get("pace")
    if pace in tiers:
        tier_name = pace
    elif is_heading:
        tier_name = "heading"
    elif sum(1 for v in cues.get("fast_verbs", ()) if v in low) >= 1 and len(words) >= 10:
        tier_name = "fast"
    elif any(k in low for k in cues.get("slow_keywords", ())) or (
        len(words) <= 14 and clean_para.endswith(("!", "...", "?"))
    ):
        tier_name = "slow"
    else:
        tier_name = "normal"

    chosen = dict(tiers[tier_name])
    if tags.get("preset") in ("warm", "cinematic", "broadcast", "podcast", "bright", "raw"):
        chosen["effect_preset"] = tags["preset"]
        chosen["gain_db"] = 1.8 if chosen["effect_preset"] == "cinematic" else 0.0
    if effect_override:
        chosen["effect_preset"] = effect_override
        chosen["gain_db"] = 1.8 if effect_override == "cinematic" else 0.0

    base_normal = float(tiers["normal"]["speed"])
    spd = float(chosen["speed"])
    if speed_override is not None:
        spd = spd * (float(speed_override) / base_normal)

    return {
        "tier": tier_name,
        "effect_preset": chosen["effect_preset"],
        "speed": _clamp_speed(spd),
        "paragraph_gap_ms": int(chosen["paragraph_gap_ms"]),
        "pause_after_s": float(chosen["pause_after_s"]),
        "gain_db": float(chosen.get("gain_db", 0.0)),
    }


def build_synthesis_plan(
    raw_text: str,
    spec: dict[str, Any],
    *,
    preset_name: str = "dynamic",
    speed_override: float | None = None,
    effect_override: str | None = None,
    use_ipa: bool = True,
    max_request_chars: int = 2000,
    split_chapters_per_part: int | None = None,
) -> list[dict[str, Any]]:
    """Parse paragraphs/chapters into grouped HTTP synthesis requests preserving pauses and dynamic tiers."""
    preset_cfg = spec["presets"][preset_name]
    ipa = IPACompiler(spec.get("phonetics_ipa", {})) if use_ipa else None
    heading_re = re.compile(spec["presets"]["dynamic"]["cue_patterns"]["heading_regex"], re.I)

    blocks = [b.strip() for b in re.split(r"\n\s*\n+", raw_text.strip()) if b.strip()]
    chapters: list[list[tuple[str, bool]]] = []
    for blk in blocks:
        is_h = bool(heading_re.match(blk))
        if is_h or not chapters:
            chapters.append([])
        chapters[-1].append((blk, is_h))

    chapter_pause_s = float(preset_cfg.get("chapter_pause_s", 0.95))
    part_groups: list[list[list[tuple[str, bool]]]] = (
        [chapters[i : i + split_chapters_per_part] for i in range(0, len(chapters), split_chapters_per_part)]
        if split_chapters_per_part and split_chapters_per_part > 0
        else [chapters]
    )

    parts_plan: list[dict[str, Any]] = []
    for p_idx, grp in enumerate(part_groups):
        reqs: list[dict[str, Any]] = []
        for ch_idx, ch_items in enumerate(grp):
            is_last_ch = ch_idx == len(grp) - 1
            cur_texts: list[str] = []
            cur_len = 0
            cur_style: dict[str, Any] | None = None

            def flush_cur(is_ch_end: bool) -> None:
                nonlocal cur_texts, cur_len, cur_style
                if not cur_texts or cur_style is None:
                    return
                pause_s = (0.0 if is_last_ch else chapter_pause_s) if is_ch_end else cur_style["pause_after_s"]
                reqs.append({
                    "id": len(reqs),
                    "chapter_idx": ch_idx,
                    "tier": cur_style["tier"],
                    "effect_preset": cur_style["effect_preset"],
                    "speed": cur_style["speed"],
                    "paragraph_gap_ms": cur_style["paragraph_gap_ms"],
                    "gain_db": cur_style["gain_db"],
                    "pause_after_s": pause_s,
                    "tts_text": "\n\n".join(cur_texts),
                })
                cur_texts, cur_len, cur_style = [], 0, None

            for raw_para, is_h in ch_items:
                tts_para, tags = prepare_tts_text(raw_para, ipa)
                if not tts_para:
                    continue
                style = resolve_paragraph_style(
                    raw_para,
                    tags,
                    preset_cfg,
                    is_heading=is_h,
                    speed_override=speed_override,
                    effect_override=effect_override,
                )
                same_style = (
                    cur_style is not None
                    and style["effect_preset"] == cur_style["effect_preset"]
                    and style["speed"] == cur_style["speed"]
                    and style["paragraph_gap_ms"] == cur_style["paragraph_gap_ms"]
                    and style["gain_db"] == cur_style["gain_db"]
                )
                if cur_texts and (not same_style or cur_len + len(tts_para) + 2 > max_request_chars):
                    flush_cur(is_ch_end=False)
                if cur_style is None:
                    cur_style = style
                cur_texts.append(tts_para)
                cur_len += len(tts_para) + 2

            flush_cur(is_ch_end=True)

        parts_plan.append({"part_idx": p_idx, "requests": reqs, "tail_pause_s": float(preset_cfg.get("tail_pause_s", 0.5))})
    return parts_plan


def _http_json(url: str, method: str = "GET", body_obj: dict[str, Any] | None = None, timeout: float = 30.0) -> dict[str, Any]:
    data = None if body_obj is None else json.dumps(body_obj).encode("utf-8")
    if method == "POST" and data is None:
        data = b""
    headers = {"Content-Type": "application/json"} if body_obj is not None else {}
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def _matching_backend_info(engines: dict[str, Any], engine: str, model_id: str, model_repo: str | None) -> tuple[dict[str, Any] | None, set[str]]:
    tts_state = engines.get("tts", {})
    backends = tts_state.get("backends") or []
    backend = next((b for b in backends if b.get("id") == engine), None)
    accepted = {model_id}
    if model_repo:
        accepted.add(model_repo)
    if backend:
        for item in backend.get("curated_models") or []:
            if item.get("key") == model_id and item.get("repo_id"):
                accepted.add(item["repo_id"])
            if model_repo and item.get("repo_id") == model_repo and item.get("key"):
                accepted.add(item["key"])
    if model_id == "kokoro":
        accepted.add("mlx-community/Kokoro-82M-bf16")
    elif model_id == "voxcpm2":
        accepted.add("mlx-community/VoxCPM2-8bit")
    return backend, accepted


def check_voicestudio_ready(
    base_url: str,
    engine: str = "mlx-audio",
    model_id: str = "kokoro",
    model_repo: str | None = None,
    *,
    timeout: float = 4.0,
) -> tuple[bool, str, dict[str, Any]]:
    """Verify VoiceStudio health, backend availability, model installation, and license acceptance."""
    if is_voicestudio_disabled():
        return False, f"{DISABLED_ENV} is enabled", {}
    try:
        health = _http_json(f"{base_url}/health", timeout=timeout)
        if health.get("status") != "ok":
            return False, f"VoiceStudio /health returned status={health.get('status')!r}", {"health": health}
        engines = _http_json(f"{base_url}/engines", timeout=timeout)
        backend, accepted = _matching_backend_info(engines, engine, model_id, model_repo)
        if backend is None:
            return False, f"VoiceStudio TTS backend {engine!r} not found", {"engines": engines}
        if not backend.get("available", False):
            return False, backend.get("reason") or f"VoiceStudio backend {engine!r} is unavailable", {"backend": backend}
        models_payload = _http_json(f"{base_url}/models", timeout=timeout)
        models = models_payload.get("models", models_payload) if isinstance(models_payload, dict) else models_payload
        if isinstance(models, list):
            match = next(
                (
                    m for m in models
                    if m.get("repo_id") in accepted
                    and (not m.get("engines") or engine in m.get("engines", []))
                ),
                None,
            )
            if match is not None:
                if not match.get("installed", False):
                    return False, f"VoiceStudio model {match.get('repo_id')} is not installed", {"model": match}
                lic = match.get("license_acceptance") or {}
                if lic.get("required") and not lic.get("accepted", False):
                    return False, f"VoiceStudio model {match.get('repo_id')} license not accepted", {"model": match}
        return True, "ok", {"health": health, "backend": backend}
    except (OSError, urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError, KeyError) as exc:
        return False, f"VoiceStudio unreachable at {base_url}: {exc}", {}


def is_unreachable_reason(reason: str) -> bool:
    """Return True when a readiness failure indicates the VoiceStudio HTTP server is offline/unreachable."""
    return reason.startswith("VoiceStudio unreachable at ")


def _find_voicestudio_cli() -> str | None:
    cli = shutil.which("voicestudio")
    if cli:
        return cli
    candidate = Path.home() / ".local" / "bin" / "voicestudio"
    if candidate.is_file() and os.access(candidate, os.X_OK):
        return str(candidate)
    return None


def start_voicestudio(
    base_url: str,
    *,
    startup_timeout_sec: float = 60.0,
    health_timeout_sec: float = 4.0,
    poll_interval_sec: float = 1.0,
) -> tuple[bool, str]:
    """Attempt to start the local VoiceStudio backend via `voicestudio voices list` and wait for /health."""
    if is_voicestudio_disabled():
        return False, f"{DISABLED_ENV} is enabled"
    host = (urllib.parse.urlparse(base_url).hostname or "").lower()
    if host not in {"127.0.0.1", "localhost", "::1"}:
        return False, f"refusing to auto-start non-local VoiceStudio URL {base_url}"
    cli = _find_voicestudio_cli()
    if not cli:
        return False, "voicestudio CLI not found on PATH or at ~/.local/bin/voicestudio"

    deadline = time.monotonic() + max(1.0, float(startup_timeout_sec))
    last_err = ""
    try:
        proc = subprocess.run(
            [cli, "voices", "list"],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            text=True,
            timeout=max(1.0, float(startup_timeout_sec)),
            check=False,
        )
        if proc.returncode != 0:
            err_line = (proc.stderr or "").strip().splitlines()[-1] if (proc.stderr or "").strip() else f"exit {proc.returncode}"
            last_err = f"`voicestudio voices list` exited {proc.returncode}: {err_line}"
    except subprocess.TimeoutExpired:
        last_err = f"`voicestudio voices list` timed out after {startup_timeout_sec:.0f}s"
    except OSError as exc:
        return False, f"failed to run `voicestudio voices list`: {exc}"

    while True:
        try:
            health = _http_json(f"{base_url}/health", timeout=min(health_timeout_sec, max(0.5, deadline - time.monotonic())))
            if health.get("status") == "ok":
                return True, "ok"
            last_err = f"/health returned status={health.get('status')!r}"
        except (OSError, urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError) as exc:
            last_err = f"/health check failed: {exc}"
        if time.monotonic() >= deadline:
            break
        time.sleep(min(poll_interval_sec, max(0.05, deadline - time.monotonic())))

    return False, last_err or "VoiceStudio failed to become healthy after startup attempt"


def ensure_voicestudio_ready(
    base_url: str,
    engine: str = "mlx-audio",
    model_id: str = "kokoro",
    model_repo: str | None = None,
    *,
    timeout: float = 4.0,
    auto_start: bool = True,
    startup_timeout_sec: float = 60.0,
) -> tuple[bool, str, dict[str, Any]]:
    """Check VoiceStudio readiness, auto-starting it once via `voicestudio voices list` if unreachable."""
    ready, reason, info = check_voicestudio_ready(
        base_url,
        engine=engine,
        model_id=model_id,
        model_repo=model_repo,
        timeout=timeout,
    )
    if ready or not auto_start or not is_unreachable_reason(reason):
        return ready, reason, info

    started, start_msg = start_voicestudio(
        base_url,
        startup_timeout_sec=startup_timeout_sec,
        health_timeout_sec=timeout,
    )
    if not started:
        return False, f"{reason} (auto-start via `voicestudio voices list` failed: {start_msg})", info

    return check_voicestudio_ready(
        base_url,
        engine=engine,
        model_id=model_id,
        model_repo=model_repo,
        timeout=timeout,
    )


def ensure_voicestudio_model(
    base_url: str,
    engine: str,
    model_id: str,
    model_repo: str | None = None,
    timeout: float = 15.0,
) -> dict[str, Any]:
    """Ensure requested mlx-audio sub-model (e.g. kokoro or voxcpm2) is active on VoiceStudio."""
    engines = _http_json(f"{base_url}/engines", timeout=timeout)
    tts_state = engines.get("tts", {})
    backend, accepted = _matching_backend_info(engines, engine, model_id, model_repo)
    active_model_id = backend.get("active_model_id") if backend else None
    if tts_state.get("active") == engine and (
        active_model_id == model_id or tts_state.get("active_model") in accepted
    ):
        return {
            "switched": False,
            "active": tts_state.get("active"),
            "active_model": tts_state.get("active_model"),
            "active_model_id": active_model_id,
        }
    res = _http_json(
        f"{base_url}/engines/select",
        method="POST",
        body_obj={"family": "tts", "backend_id": engine, "model_id": model_id},
        timeout=timeout,
    )
    return {"switched": True, "response": res}


def flush_voicestudio_memory(base_url: str, timeout: float = 30.0) -> dict[str, Any] | None:
    """Unload active VoiceStudio weights from unified memory before Chromium/Blender runs."""
    try:
        return _http_json(f"{base_url}/system/flush-memory?unload_model=true", method="POST", timeout=timeout)
    except Exception:
        return None


def request_generate_wav(
    base_url: str,
    text: str,
    *,
    engine: str,
    voice: str | None = None,
    profile_id: str | None = None,
    instruct: str | None = None,
    language: str = "en",
    speed: float = 1.0,
    effect_preset: str = "broadcast",
    wav_bits: str = "16",
    seed: int = 42,
    paragraph_gap_ms: int = 0,
    max_chunk_chars: int = 800,
    crossfade_ms: int = 50,
    trim_engine_silence: bool = True,
    pronounce: bool = True,
    timeout_sec: float = 300.0,
) -> tuple[bytes, dict[str, str], float]:
    """Call VoiceStudio POST /generate and return raw WAV bytes, headers, and wall duration."""
    fields: dict[str, str] = {
        "text": text,
        "engine": engine,
        "language": language,
        "speed": f"{speed:g}",
        "effect_preset": effect_preset,
        "wav_bits": str(wav_bits),
        "seed": str(seed),
        "paragraph_gap_ms": str(paragraph_gap_ms),
        "max_chunk_chars": str(max_chunk_chars),
        "crossfade_ms": str(crossfade_ms),
        "trim_engine_silence": "true" if trim_engine_silence else "false",
        "pronounce": "true" if pronounce else "false",
    }
    if voice:
        fields["preset_voice"] = voice
    if profile_id:
        fields["profile_id"] = profile_id
    if instruct:
        fields["instruct"] = instruct
    form = urllib.parse.urlencode(fields).encode("utf-8")
    t0 = time.perf_counter()
    req = urllib.request.Request(f"{base_url}/generate", data=form, method="POST")
    with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
        headers = {k.lower(): v for k, v in resp.headers.items()}
        payload = resp.read()
    return payload, headers, round(time.perf_counter() - t0, 3)


def synthesize_plan(
    plan: list[dict[str, Any]],
    out_paths: list[Path],
    spec: dict[str, Any],
    *,
    base_url: str,
    quality_name: str = "high",
    bits_override: str | None = None,
    voice_override: str | None = None,
    language_override: str | None = None,
    seed_override: int | None = None,
    work_dir: Path | None = None,
    flush_after: bool = True,
    log_cb: Callable[[str], None] | None = None,
) -> dict[str, Any]:
    """Synthesize all planned parts against VoiceStudio, stitch at target bit depth, and flush model memory."""
    api = spec["api"]
    q = spec["quality_tiers"][quality_name]
    wav_bits = bits_override or q["wav_bits"]
    engine = api["engine"]
    voice = voice_override or api["voice"]
    language = language_override or api["language"]
    seed = int(seed_override if seed_override is not None else api.get("seed", 42))
    sample_rate = int(api.get("sample_rate", 24000))

    ensure_info = ensure_voicestudio_model(base_url, engine, api["model_id"])
    if log_cb:
        log_cb(f"[engine] {ensure_info}")

    total_reqs = sum(len(p["requests"]) for p in plan)
    done_reqs = 0
    total_gen_s = 0.0
    total_speech_s = 0.0
    parts_meta: list[dict[str, Any]] = []

    for part, out_wav in zip(plan, out_paths):
        p_idx = part["part_idx"]
        part_arrays: list[np.ndarray] = []
        pdir = (work_dir / f"part_{p_idx + 1}") if work_dir else None
        if pdir:
            pdir.mkdir(parents=True, exist_ok=True)

        for req in part["requests"]:
            done_reqs += 1
            cpath = (pdir / f"chunk_{req['id']:04d}.wav") if pdir else None
            if cpath and cpath.exists() and cpath.stat().st_size > 44:
                wav_bytes = cpath.read_bytes()
                gen_s = 0.0
                cached = True
            else:
                wav_bytes, headers, wall_s = request_generate_wav(
                    base_url,
                    req["tts_text"],
                    engine=engine,
                    voice=voice,
                    language=language,
                    speed=req["speed"],
                    effect_preset=req["effect_preset"],
                    wav_bits=wav_bits,
                    seed=seed,
                    paragraph_gap_ms=req["paragraph_gap_ms"],
                    max_chunk_chars=int(q["max_chunk_chars"]),
                    crossfade_ms=int(q["crossfade_ms"]),
                    trim_engine_silence=bool(q["trim_engine_silence"]),
                    pronounce=bool(q["pronounce"]),
                    timeout_sec=float(api.get("request_timeout_sec", 300.0)),
                )
                gen_s = float(headers.get("x-gen-time") or wall_s)
                total_gen_s += gen_s
                cached = False
                if cpath:
                    tmp = cpath.with_suffix(".tmp.wav")
                    tmp.write_bytes(wav_bytes)
                    tmp.replace(cpath)

            samples, sr = decode_wav_bytes(wav_bytes)
            if sr != sample_rate:
                raise RuntimeError(f"Expected {sample_rate} Hz WAV from VoiceStudio, got {sr} Hz")
            gain_db = float(req.get("gain_db", 0.0))
            if gain_db != 0.0 and samples.size:
                samples = samples * float(10.0 ** (gain_db / 20.0))
            dur = len(samples) / float(sample_rate)
            total_speech_s += dur
            part_arrays.append(samples)
            if req["pause_after_s"] > 0:
                part_arrays.append(np.zeros(int(req["pause_after_s"] * sample_rate), dtype=np.float32))
            if log_cb:
                tag = "cache" if cached else f"gen={gen_s:.2f}s"
                log_cb(
                    f"[{done_reqs}/{total_reqs}] tier={req['tier']} preset={req['effect_preset']} "
                    f"spd={req['speed']:.2f}x dur={dur:.2f}s ({tag})"
                )

        if part["tail_pause_s"] > 0:
            part_arrays.append(np.zeros(int(part["tail_pause_s"] * sample_rate), dtype=np.float32))

        merged = np.concatenate(part_arrays) if part_arrays else np.zeros(0, dtype=np.float32)
        out_bytes = encode_wav_bytes(merged, sample_rate, wav_bits=wav_bits, peak_ceiling_dbfs=float(q["peak_ceiling_dbfs"]))
        out_wav.parent.mkdir(parents=True, exist_ok=True)
        tmp_out = out_wav.with_suffix(".tmp.wav")
        tmp_out.write_bytes(out_bytes)
        tmp_out.replace(out_wav)
        parts_meta.append({
            "out_wav": str(out_wav),
            "bytes": len(out_bytes),
            "duration_sec": round(len(merged) / float(sample_rate), 3),
            "wav_bits": wav_bits,
            "sample_rate": sample_rate,
        })

    flush_res = None
    if flush_after:
        flush_res = _http_json(f"{base_url}/system/flush-memory?unload_model=true", method="POST")

    return {
        "voice": voice,
        "quality": quality_name,
        "wav_bits": wav_bits,
        "requests": total_reqs,
        "speech_sec": round(total_speech_s, 3),
        "gen_sec": round(total_gen_s, 3),
        "parts": parts_meta,
        "flush_result": flush_res,
    }
