#!/usr/bin/env python3
"""
tests/test-host-profiles.py
Tests for specs/host-profiles.json, src/pipeline/hostprofile.py, studio.py doctor,
and dual-device (8 GB / 16 GB) profile propagation across studio.py and session-guard.py.

    .venv/bin/python tests/test-host-profiles.py
"""
from __future__ import annotations

import argparse
import importlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "src"))
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from pipeline import hostprofile  # noqa: E402

studio = importlib.import_module("studio")
studio.ensure_schema_python()
visual_director = importlib.import_module("visual-director")


class HostProfileTests(unittest.TestCase):
    def setUp(self):
        self._old_env = os.environ.get(hostprofile.ENV_VAR)

    def tearDown(self):
        if self._old_env is None:
            os.environ.pop(hostprofile.ENV_VAR, None)
        else:
            os.environ[hostprofile.ENV_VAR] = self._old_env

    def test_spec_contains_dual_baselines_and_invariants(self):
        spec = hostprofile.load_spec()
        self.assertEqual(set(spec["profiles"]), {"apple-silicon-8gb", "apple-silicon-16gb"})
        inv = spec["portability_invariants"]
        self.assertEqual(inv["heavy_lock"], "heavy")
        self.assertGreaterEqual(inv["render_segments_above_sec"], 180)
        p8 = spec["profiles"]["apple-silicon-8gb"]
        p16 = spec["profiles"]["apple-silicon-16gb"]
        self.assertTrue(p8["hyperframes_low_memory_mode"])
        self.assertFalse(p16["hyperframes_low_memory_mode"])
        self.assertGreater(p16["heavy_reserve_gb"], p8["heavy_reserve_gb"])

    def test_auto_detection_thresholds_and_fallback(self):
        os.environ.pop(hostprofile.ENV_VAR, None)
        p8 = hostprofile.resolve_host_profile(total_gb=8.0)
        self.assertEqual(p8["id"], "apple-silicon-8gb")
        self.assertEqual(hostprofile.hyperframes_render_flags(profile=p8), ["--low-memory-mode"])

        p12 = hostprofile.resolve_host_profile(total_gb=12.0)
        self.assertEqual(p12["id"], "apple-silicon-8gb")

        p16 = hostprofile.resolve_host_profile(total_gb=16.0)
        self.assertEqual(p16["id"], "apple-silicon-16gb")
        self.assertEqual(p16["heavy_reserve_gb"], 2.0)
        self.assertEqual(hostprofile.hyperframes_render_flags(profile=p16), [])

        with mock.patch.object(hostprofile, "total_memory_gb", return_value=None):
            fallback = hostprofile.resolve_host_profile()
        self.assertEqual(fallback["id"], "apple-silicon-8gb")
        self.assertEqual(fallback["source"], "fallback")
        self.assertEqual(hostprofile.hyperframes_render_flags(profile=fallback), ["--low-memory-mode"])

    def test_env_and_explicit_overrides(self):
        os.environ[hostprofile.ENV_VAR] = "8gb"
        p = hostprofile.resolve_host_profile(total_gb=16.0)
        self.assertEqual(p["id"], "apple-silicon-8gb")
        self.assertEqual(hostprofile.hyperframes_render_flags(profile=p), ["--low-memory-mode"])

        os.environ[hostprofile.ENV_VAR] = "16gb"
        p = hostprofile.resolve_host_profile(total_gb=8.0)
        self.assertEqual(p["id"], "apple-silicon-16gb")
        self.assertEqual(hostprofile.hyperframes_render_flags(profile=p), [])

        os.environ[hostprofile.ENV_VAR] = "auto"
        self.assertEqual(hostprofile.resolve_host_profile(total_gb=16.0)["id"], "apple-silicon-16gb")

        self.assertEqual(hostprofile.hyperframes_render_flags(low_memory=True), ["--low-memory-mode"])
        self.assertEqual(hostprofile.hyperframes_render_flags(low_memory=False), [])

        with self.assertRaises(ValueError):
            hostprofile.resolve_host_profile(override="32gb")

    def test_studio_build_plan_respects_host_profile(self):
        with tempfile.TemporaryDirectory() as td:
            tmpdir = Path(td)
            orig_projects = studio.PROJECTS_DIR
            try:
                studio.PROJECTS_DIR = tmpdir
                studio.cmd_new(argparse.Namespace(
                    slug="host-plan-smoke",
                    template="illustrated-explainer",
                    title="Host Plan Smoke",
                    style=None,
                    style_template=None,
                    formats="portrait",
                    video_type="short",
                    category="technology",
                ))
                pdir = tmpdir / "technology" / "host-plan-smoke"

                os.environ[hostprofile.ENV_VAR] = "8gb"
                plan8 = studio.build_plan(pdir, None, ["portrait"])
                render8 = next(s for s in plan8 if s["stage"] == "render:portrait")
                self.assertIn("--low-memory-mode", render8["cmd"])

                os.environ[hostprofile.ENV_VAR] = "16gb"
                plan16 = studio.build_plan(pdir, None, ["portrait"])
                render16 = next(s for s in plan16 if s["stage"] == "render:portrait")
                self.assertNotIn("--low-memory-mode", render16["cmd"])
            finally:
                studio.PROJECTS_DIR = orig_projects

    def test_studio_doctor_json_output(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = studio.cmd_doctor(argparse.Namespace(json=True, strict=False))
        self.assertEqual(rc, 0)
        payload = json.loads(buf.getvalue())
        self.assertIn("host", payload)
        self.assertIn(payload["host"]["id"], {"apple-silicon-8gb", "apple-silicon-16gb"})
        self.assertIn("tools", payload)
        self.assertIn("python", payload)
        self.assertIn("caches", payload)
        self.assertEqual(set(payload["baselines"]), {"apple-silicon-8gb", "apple-silicon-16gb"})

    def test_session_guard_status_and_standalone_fallback(self):
        for env_val, expected in (("8gb", "apple-silicon-8gb"), ("16gb", "apple-silicon-16gb")):
            env = dict(os.environ)
            env[hostprofile.ENV_VAR] = env_val
            res = subprocess.run(
                [sys.executable, str(REPO_ROOT / "scripts" / "session-guard.py"), "status"],
                cwd=REPO_ROOT, env=env, capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertIn(expected, res.stdout)

        with tempfile.TemporaryDirectory() as td:
            isolated = Path(td) / "scripts"
            isolated.mkdir()
            copied = isolated / "session-guard.py"
            shutil.copyfile(REPO_ROOT / "scripts" / "session-guard.py", copied)
            res = subprocess.run(
                [sys.executable, str(copied), "status"],
                cwd=td, capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertIn("Host profile:", res.stdout)

    def test_visual_director_handles_permission_error(self):
        with mock.patch("pathlib.Path.glob", side_effect=PermissionError("sandbox")):
            cands = visual_director.blender_candidates()
            self.assertIsInstance(cands, list)
        with mock.patch("pathlib.Path.is_file", side_effect=PermissionError("sandbox")):
            self.assertIsNone(visual_director.find_blender())

    def test_default_tts_device_routing(self):
        p8 = hostprofile.resolve_host_profile(total_gb=8.0)
        p16 = hostprofile.resolve_host_profile(total_gb=16.0)
        self.assertEqual(p8["id"], "apple-silicon-8gb")
        self.assertEqual(p16["id"], "apple-silicon-16gb")
        self.assertEqual(p8["default_tts"]["provider"], "voicestudio")
        self.assertEqual(p8["default_tts"]["engine"], "mlx-audio")
        self.assertEqual(p8["default_tts"]["model_id"], "kokoro")
        self.assertEqual(p8["default_tts"]["model_repo"], "mlx-community/Kokoro-82M-bf16")
        self.assertEqual(p16["default_tts"]["provider"], "voicestudio")
        self.assertEqual(p16["default_tts"]["engine"], "mlx-audio")
        self.assertEqual(p16["default_tts"]["model_id"], "voxcpm2")
        self.assertEqual(p16["default_tts"]["model_repo"], "mlx-community/VoxCPM2-8bit")
        self.assertEqual(p16["default_tts"]["default_profile_id"], "demo0001")

        cfg8 = hostprofile.default_tts_config("8gb")
        cfg16 = hostprofile.default_tts_config("16gb")
        self.assertEqual(cfg8["host_profile"], "apple-silicon-8gb")
        self.assertEqual(cfg8["model_id"], "kokoro")
        self.assertEqual(cfg16["host_profile"], "apple-silicon-16gb")
        self.assertEqual(cfg16["model_id"], "voxcpm2")


if __name__ == "__main__":
    unittest.main(verbosity=2)
