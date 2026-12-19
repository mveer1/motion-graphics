#!/usr/bin/env python3
"""Unit and integration tests for voice-director routing, VoiceStudio 8GB/16GB defaults, and Kokoro fallback."""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import sys
import tempfile
import types
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from unittest import mock
import wave

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = REPO_ROOT / "src"
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from pipeline import hostprofile, narration, voicestudio  # noqa: E402
import studio  # noqa: E402


def _load_script(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


def _install_fake_kokoro(test_case: unittest.TestCase):
    calls = []

    class FakeTensor:
        def __init__(self, arr):
            self._arr = arr

        def numpy(self):
            return self._arr

    class FakeResult:
        def __init__(self, arr):
            self.audio = FakeTensor(arr)

    class FakePipeline:
        def __init__(self, lang_code="a"):
            self.lang_code = lang_code

        def __call__(self, text, voice="am_michael", speed=1.0):
            calls.append((text, voice, speed, self.lang_code))
            n = max(2400, min(24000, len(text) * 400))
            t = np.linspace(0.0, n / 24000.0, num=n, endpoint=False, dtype=np.float32)
            yield FakeResult((0.2 * np.sin(2.0 * np.pi * 220.0 * t)).astype(np.float32))

    fake = types.ModuleType("kokoro")
    fake.KPipeline = FakePipeline
    old = sys.modules.get("kokoro")
    sys.modules["kokoro"] = fake
    if old is None:
        test_case.addCleanup(sys.modules.pop, "kokoro", None)
    else:
        test_case.addCleanup(sys.modules.__setitem__, "kokoro", old)
    return calls


class _FakeHTTPResponse:
    def __init__(self, payload: bytes, content_type: str = "application/json"):
        self._buf = io.BytesIO(payload)
        self.headers = {"Content-Type": content_type, "Content-Length": str(len(payload))}
        self.status = 200

    def read(self, n: int = -1) -> bytes:
        return self._buf.read(n)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self._buf.close()
        return False


class _MockVoiceStudioRouter:
    """In-process mock for VoiceStudio loopback endpoints used through urllib.request.urlopen."""

    def __init__(self, *, generate_sr: int = 24000, online: bool = True):
        self.online = online
        self.active_engine = "mlx-audio"
        self.active_model_id = "kokoro"
        self.active_model_repo = "mlx-community/Kokoro-82M-bf16"
        self.generate_sr = generate_sr
        self.selected: list[dict] = []
        self.generated: list[dict[str, list[str]]] = []
        self.flushed = 0

    def __call__(self, req, timeout=None):
        if not self.online:
            raise urllib.error.URLError("Connection refused (mock offline)")
        url = req.full_url
        parsed = urllib.parse.urlparse(url)
        path = parsed.path
        method = req.get_method()
        body = req.data or b""

        if method == "GET" and path == "/health":
            return _FakeHTTPResponse(json.dumps({"status": "ok", "version": "0.5.9-beta.12"}).encode("utf-8"))
        if method == "GET" and path == "/engines":
            payload = {
                "tts": {
                    "active": self.active_engine,
                    "active_model": self.active_model_repo,
                    "backends": [{
                        "id": "mlx-audio",
                        "available": True,
                        "active_model_id": self.active_model_id,
                        "curated_models": [
                            {"key": "kokoro", "repo_id": "mlx-community/Kokoro-82M-bf16"},
                            {"key": "voxcpm2", "repo_id": "mlx-community/VoxCPM2-8bit"},
                        ],
                    }],
                }
            }
            return _FakeHTTPResponse(json.dumps(payload).encode("utf-8"))
        if method == "GET" and path == "/models":
            payload = {
                "models": [
                    {
                        "repo_id": "mlx-community/Kokoro-82M-bf16",
                        "engines": ["mlx-audio"],
                        "installed": True,
                        "license_acceptance": {"required": False, "accepted": True},
                    },
                    {
                        "repo_id": "mlx-community/VoxCPM2-8bit",
                        "engines": ["mlx-audio"],
                        "installed": True,
                        "license_acceptance": {"required": False, "accepted": True},
                    },
                ]
            }
            return _FakeHTTPResponse(json.dumps(payload).encode("utf-8"))
        if method == "POST" and path == "/engines/select":
            obj = json.loads(body.decode("utf-8"))
            self.selected.append(obj)
            self.active_engine = obj.get("backend_id", "mlx-audio")
            self.active_model_id = obj.get("model_id", "kokoro")
            self.active_model_repo = (
                "mlx-community/VoxCPM2-8bit"
                if self.active_model_id == "voxcpm2"
                else "mlx-community/Kokoro-82M-bf16"
            )
            return _FakeHTTPResponse(json.dumps({"ok": True, "active_model_id": self.active_model_id}).encode("utf-8"))
        if method == "POST" and path == "/system/flush-memory":
            self.flushed += 1
            return _FakeHTTPResponse(json.dumps({"unloaded_model": True}).encode("utf-8"))
        if method == "POST" and path == "/generate":
            form = urllib.parse.parse_qs(body.decode("utf-8"), keep_blank_values=True)
            self.generated.append(form)
            sr = self.generate_sr
            dur = 0.6
            t = np.linspace(0.0, dur, int(sr * dur), endpoint=False, dtype=np.float32)
            samples = (0.25 * np.sin(2.0 * np.pi * 260.0 * t)).astype(np.float32)
            wav_bytes = voicestudio.encode_wav_bytes(samples, sr, wav_bits="16")
            return _FakeHTTPResponse(wav_bytes, content_type="audio/wav")
        raise urllib.error.HTTPError(url, 404, f"Not found: {method} {path}", {}, None)


def _make_studio_project(
    root: Path,
    slug: str = "sample-film",
    *,
    category: str = "technology",
    style_template: str | None = None,
    audio_cfg: dict | None = None,
    scenes: list[dict] | None = None,
) -> Path:
    pdir = root / slug
    (pdir / "src").mkdir(parents=True, exist_ok=True)
    audio = {
        "narration": True,
        "music": {"enabled": False},
        "sfx": False,
        "captions": False,
        "loudness_target_lufs": -16,
        "loudness_tolerance_lu": 2,
    }
    if audio_cfg:
        audio.update(audio_cfg)
    proj = {
        "spec_version": 2,
        "slug": slug,
        "title": "Sample Film",
        "template": "illustrated-explainer",
        "style": "editorial-light",
        "fps": 30,
        "duration_sec": 30,
        "quality": "looks",
        "timing": {"source": "narration"},
        "formats": [{"id": "landscape", "width": 1280, "height": 720, "primary": True, "platform": "website"}],
        "audio": audio,
    }
    if style_template:
        proj["style_template"] = {"id": style_template}
    (pdir / "project.json").write_text(json.dumps(proj, indent=2), encoding="utf-8")
    brief = {
        "spec_version": 1,
        "slug": slug,
        "title": "Sample Film",
        "objective": "Verify voice-director synthesis and validation behavior.",
        "audience": "Engineers",
        "categories": [category],
        "platforms": ["website"],
        "deliverables": {
            "formats": ["landscape"],
            "duration_sec": {"min": 15, "target": 30, "max": 60},
        },
        "message": {"core_message": "Voice presets work.", "key_points": ["8GB", "16GB"]},
        "tone": {"emotional_response": ["clarity"], "keywords": ["editorial"], "avoid": []},
        "constraints": ["Keep captions clean"],
        "assets_provided": [],
        "references": [],
        "audio": {"narration": "required", "music": "none", "sfx": "none", "captions": False},
        "research": {"required": False, "reason": "No factual claims."},
        "complexity": "simple",
        "creative_directions": [{
            "id": "direction-a",
            "name": "Editorial Diagram",
            "concept": "Clean annotated diagram.",
            "visual_identity": {"style_system": "editorial-light", "palette": "paper", "typography": "sans", "texture": "matte"},
            "motion_language": {"personality": "curious-wit", "signature_moves": ["slide"], "transitions": "cut"},
            "composition": {"approach": "centered stage"},
            "pacing": "measured",
            "why_it_fits": "Fits explainer",
        }],
        "selected_direction": "direction-a",
        "success_criteria": ["Readable captions"],
    }
    (pdir / "brief.json").write_text(json.dumps(brief, indent=2), encoding="utf-8")
    scene_list = scenes or [
        {"id": "s1", "title": "Hook", "text": "Why does $2.4T vanish in milliseconds?"},
        {"id": "s2", "title": "Mechanic", "text": "Brahma creates the cosmos.", "tts_text": "[Brahma](/brˈɑːmə/) creates the cosmos."},
    ]
    (pdir / "src" / "narration.json").write_text(json.dumps({"scenes": scene_list}, indent=2), encoding="utf-8")
    (pdir / "src" / "index.html").write_text(
        '<!doctype html><html><body><div id="root" data-composition="true" data-duration="30"><script>window.__timelines={};</script></div></body></html>',
        encoding="utf-8",
    )
    return pdir


class VoiceDirectorRoutingTests(unittest.TestCase):
    def setUp(self):
        self._old_disable = os.environ.pop(voicestudio.DISABLED_ENV, None)
        self._old_hp = os.environ.pop(hostprofile.ENV_VAR, None)

    def tearDown(self):
        if self._old_disable is None:
            os.environ.pop(voicestudio.DISABLED_ENV, None)
        else:
            os.environ[voicestudio.DISABLED_ENV] = self._old_disable
        if self._old_hp is None:
            os.environ.pop(hostprofile.ENV_VAR, None)
        else:
            os.environ[hostprofile.ENV_VAR] = self._old_hp

    def test_device_defaults_and_preset_routing(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            pdir = _make_studio_project(root, category="technology", style_template="systems-blueprint")

            req8 = narration.resolve_request(pdir, host_profile_override="8gb")
            self.assertEqual(req8["host_profile"], "apple-silicon-8gb")
            self.assertEqual(req8["provider"], "voicestudio")
            self.assertEqual(req8["model_id"], "kokoro")
            self.assertEqual(req8["model_repo"], "mlx-community/Kokoro-82M-bf16")
            self.assertEqual(req8["voice_preset"], "technical-explainer")
            self.assertEqual(req8["voice"], "am_michael")

            req16 = narration.resolve_request(pdir, host_profile_override="16gb")
            self.assertEqual(req16["host_profile"], "apple-silicon-16gb")
            self.assertEqual(req16["provider"], "voicestudio")
            self.assertEqual(req16["model_id"], "voxcpm2")
            self.assertEqual(req16["model_repo"], "mlx-community/VoxCPM2-8bit")
            self.assertEqual(req16["profile_id"], "demo0001")
            self.assertIn("technical explainer", req16["instruct"])

            p_myth = _make_studio_project(root, "myth", category="mythology", style_template="mythic-tale")
            req_myth = narration.resolve_request(p_myth, host_profile_override="16gb")
            self.assertEqual(req_myth["voice_preset"], "mythic")
            self.assertEqual(req_myth["effect_preset"], "warm")
            self.assertEqual(req_myth["fallback_voice"], "bm_george")

            req_design = narration.resolve_request(
                pdir,
                host_profile_override="16gb",
                instruct="female, british accent, warm studio mentor",
            )
            self.assertIsNone(req_design["profile_id"])
            self.assertIn("british accent", req_design["instruct"])

            p_legacy = _make_studio_project(root, "legacy-adam", audio_cfg={"voice": "am_adam"})
            req_legacy = narration.resolve_request(p_legacy, host_profile_override="8gb")
            self.assertEqual(req_legacy["voice"], "am_adam")
            self.assertNotEqual(req_legacy["fallback_voice"], "am_adam")

    def test_prepare_tts_text_ipa_and_resample(self):
        ipa = voicestudio.IPACompiler({"Brahma": "brˈɑːmə"})
        raw = "[Brahma](/brˈɑːmə/) watches $2.4T move."

        kokoro_txt, _ = voicestudio.prepare_tts_text(raw, ipa, model_id="kokoro", normalize_units=True)
        self.assertIn("(/brˈɑːmə/)", kokoro_txt)
        self.assertIn("trillion", kokoro_txt)

        vox_txt, _ = voicestudio.prepare_tts_text(raw, ipa, model_id="voxcpm2", normalize_units=True)
        self.assertNotIn("(/", vox_txt)
        self.assertIn("Brahma", vox_txt)
        self.assertIn("trillion", vox_txt)

        samples_48k = np.ones(48000, dtype=np.float32)
        down = voicestudio.resample_mono_f32(samples_48k, 48000, 24000)
        self.assertEqual(len(down), 24000)

    def test_build_audio_8gb_kokoro_and_16gb_voxcpm2_with_resample(self):
        build_audio = _load_script("build_audio_ut", REPO_ROOT / "scripts" / "build-audio.py")
        router = _MockVoiceStudioRouter(generate_sr=48000)

        with tempfile.TemporaryDirectory() as td, mock.patch("urllib.request.urlopen", side_effect=router):
            pdir = _make_studio_project(Path(td), "dual-test")

            # 8 GB host -> VoiceStudio kokoro, single preset_voice ID
            os.environ[hostprofile.ENV_VAR] = "8gb"
            with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                tl8 = build_audio.build_audio(
                    pdir,
                    voice_override="am_michael:0.7,af_bella:0.3",
                    voicestudio_url="http://127.0.0.1:3900",
                    force=True,
                )
            self.assertEqual(tl8["provider"], "voicestudio")
            self.assertEqual(tl8["model_id"], "kokoro")
            self.assertFalse(tl8["fallback_used"])
            self.assertGreaterEqual(router.flushed, 1)
            self.assertTrue(all(g.get("preset_voice") == ["am_michael"] for g in router.generated))

            with wave.open(str(pdir / "audio" / "s1.wav"), "rb") as w:
                self.assertEqual(w.getframerate(), 24000)
                self.assertEqual(w.getnchannels(), 1)
                self.assertEqual(w.getsampwidth(), 2)

            # 16 GB host -> VoiceStudio voxcpm2, switches model, strips IPA, resamples 48kHz -> 24kHz
            router.selected.clear()
            router.generated.clear()
            os.environ[hostprofile.ENV_VAR] = "16gb"
            with contextlib.redirect_stdout(io.StringIO()):
                tl16 = build_audio.build_audio(pdir, voicestudio_url="http://127.0.0.1:3900", force=True)
            self.assertEqual(tl16["provider"], "voicestudio")
            self.assertEqual(tl16["model_id"], "voxcpm2")
            self.assertEqual(tl16["profile_id"], "demo0001")
            self.assertFalse(tl16["fallback_used"])
            self.assertTrue(any(s.get("model_id") == "voxcpm2" for s in router.selected))
            self.assertTrue(all("preset_voice" not in g for g in router.generated))
            self.assertTrue(any(g.get("profile_id") == ["demo0001"] for g in router.generated))
            s2_sent = router.generated[-1]["text"][0]
            self.assertIn("Brahma", s2_sent)
            self.assertNotIn("(/", s2_sent)
            with wave.open(str(pdir / "audio" / "s2.wav"), "rb") as w:
                self.assertEqual(w.getframerate(), 24000)

    def test_build_audio_fallback_notice_no_fallback_and_recovery(self):
        build_audio = _load_script("build_audio_ut2", REPO_ROOT / "scripts" / "build-audio.py")
        calls = _install_fake_kokoro(self)
        router = _MockVoiceStudioRouter(generate_sr=24000, online=False)

        with tempfile.TemporaryDirectory() as td, \
                mock.patch("urllib.request.urlopen", side_effect=router), \
                mock.patch.object(voicestudio, "start_voicestudio", return_value=(False, "mock start failed")) as mock_start:
            pdir = _make_studio_project(Path(td), "fb-test")
            os.environ[hostprofile.ENV_VAR] = "16gb"

            stderr_buf = io.StringIO()
            stdout_buf = io.StringIO()
            with contextlib.redirect_stderr(stderr_buf), contextlib.redirect_stdout(stdout_buf):
                tl_fb = build_audio.build_audio(pdir, voicestudio_url="http://127.0.0.1:3900")

            self.assertEqual(mock_start.call_count, 1)
            self.assertTrue(tl_fb["fallback_used"])
            self.assertIn("auto-start via `voicestudio voices list` failed", tl_fb["fallback_reason"])
            self.assertEqual(tl_fb["provider"], "kokoro")
            self.assertEqual(tl_fb["intended_provider"], "voicestudio")
            self.assertEqual(tl_fb["intended_engine"], "voicestudio:mlx-audio:voxcpm2")
            self.assertEqual(tl_fb["voice"], "am_michael")
            self.assertIn("FALLBACK NOTICE", stderr_buf.getvalue())
            self.assertIn("voicestudio voices list", stderr_buf.getvalue())
            self.assertIn("USER NOTIFICATION REQUIRED", stdout_buf.getvalue())
            self.assertEqual(len(calls), 2)

            # studio.validate_project warns on fallback_used, retired am_adam, and unknown voice_preset
            rep = studio.validate_project(pdir)
            schema_errs = [e for e in rep.errors if "video-spec" in e or "brief-spec" in e]
            self.assertFalse(schema_errs, schema_errs)
            self.assertTrue(any("local Kokoro fallback" in w and "voicestudio voices list" in w for w in rep.warnings), rep.warnings)

            proj_path = pdir / "project.json"
            proj_obj = json.loads(proj_path.read_text(encoding="utf-8"))
            proj_obj["audio"]["voice"] = "am_adam"
            proj_path.write_text(json.dumps(proj_obj), encoding="utf-8")
            rep_adam = studio.validate_project(pdir)
            self.assertTrue(any("MGT-007" in w for w in rep_adam.warnings), rep_adam.warnings)

            proj_obj["audio"].pop("voice", None)
            proj_obj["audio"]["voice_preset"] = "does-not-exist"
            proj_path.write_text(json.dumps(proj_obj), encoding="utf-8")
            rep_preset = studio.validate_project(pdir)
            self.assertTrue(any("does-not-exist" in e for e in rep_preset.errors), rep_preset.errors)

            # Reset project audio cleanly and check --no-fallback refuses silent fallback
            proj_obj["audio"].pop("voice_preset", None)
            proj_path.write_text(json.dumps(proj_obj), encoding="utf-8")

            no_fb_err = io.StringIO()
            with contextlib.redirect_stderr(no_fb_err):
                with self.assertRaises(SystemExit) as cm:
                    build_audio.build_audio(pdir, force=True, allow_fallback_override=False, voicestudio_url="http://127.0.0.1:3900")
                self.assertEqual(cm.exception.code, 1)
            self.assertIn("voicestudio voices list", no_fb_err.getvalue())

            # When VoiceStudio recovers online, building again upgrades from fallback and archives old audio
            router.online = True
            with contextlib.redirect_stdout(io.StringIO()):
                tl_up = build_audio.build_audio(pdir, voicestudio_url="http://127.0.0.1:3900")
            self.assertEqual(tl_up["provider"], "voicestudio")
            self.assertEqual(tl_up["model_id"], "voxcpm2")
            self.assertFalse(tl_up["fallback_used"])
            hist_dirs = list((pdir / "audio" / "history").iterdir())
            self.assertTrue(hist_dirs)

    def test_synth_and_measure_primary_and_fallback(self):
        synth_mod = _load_script(
            "synth_measure_ut",
            REPO_ROOT / ".claude" / "skills" / "voice-director" / "scripts" / "synth-and-measure.py",
        )
        _install_fake_kokoro(self)
        router = _MockVoiceStudioRouter(generate_sr=48000, online=True)

        with tempfile.TemporaryDirectory() as td, mock.patch("urllib.request.urlopen", side_effect=router):
            out_primary = str(Path(td) / "primary.wav")
            os.environ[hostprofile.ENV_VAR] = "16gb"
            with contextlib.redirect_stdout(io.StringIO()):
                res1 = synth_mod.run(
                    "First benchmark line for [Brahma](/brˈɑːmə/).",
                    out_primary,
                    preset="technical-explainer",
                    url="http://127.0.0.1:3900",
                )
            self.assertEqual(res1["provider"], "voicestudio")
            self.assertEqual(res1["model_id"], "voxcpm2")
            self.assertFalse(res1["fallback_used"])
            self.assertGreaterEqual(router.flushed, 1)

            # Fallback path when VoiceStudio is offline and auto-start fails
            router.online = False
            out_fb = str(Path(td) / "fallback.wav")
            stderr_buf = io.StringIO()
            with mock.patch.object(voicestudio, "start_voicestudio", return_value=(False, "mock start failed")) as mock_start, \
                    contextlib.redirect_stderr(stderr_buf), contextlib.redirect_stdout(io.StringIO()):
                res2 = synth_mod.run(
                    "Fallback benchmark line.",
                    out_fb,
                    preset="documentary",
                    url="http://127.0.0.1:3900",
                    smart=False,
                )
            self.assertEqual(mock_start.call_count, 1)
            self.assertEqual(res2["provider"], "kokoro")
            self.assertTrue(res2["fallback_used"])
            self.assertTrue(res2["fallback_reason"])
            self.assertIn("FALLBACK NOTICE", stderr_buf.getvalue())
            self.assertIn("voicestudio voices list", stderr_buf.getvalue())

    def test_ensure_voicestudio_ready_autostarts_before_fallback(self):
        build_audio = _load_script("build_audio_ut3", REPO_ROOT / "scripts" / "build-audio.py")
        calls = _install_fake_kokoro(self)
        router = _MockVoiceStudioRouter(generate_sr=24000, online=False)

        def _bring_online(base_url, **kwargs):
            router.online = True
            return True, "ok"

        with tempfile.TemporaryDirectory() as td, \
                mock.patch("urllib.request.urlopen", side_effect=router), \
                mock.patch.object(voicestudio, "start_voicestudio", side_effect=_bring_online) as mock_start:
            pdir = _make_studio_project(Path(td), "autostart-test")
            os.environ[hostprofile.ENV_VAR] = "16gb"
            with contextlib.redirect_stdout(io.StringIO()):
                tl = build_audio.build_audio(pdir, voicestudio_url="http://127.0.0.1:3900")
            self.assertEqual(mock_start.call_count, 1)
            self.assertEqual(tl["provider"], "voicestudio")
            self.assertFalse(tl["fallback_used"])
            self.assertEqual(len(calls), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
