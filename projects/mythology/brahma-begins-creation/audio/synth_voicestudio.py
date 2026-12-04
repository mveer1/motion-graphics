#!/usr/bin/env python3
"""Synthesize scene narration via local VoiceStudio API with warm/cinematic presets and dramatic pauses.

Records clean display text in audio/timeline.json and omits top-level 'speed' so downstream
`studio.py build` keeps VoiceStudio WAVs intact rather than overwriting with plain Kokoro.
"""
from __future__ import annotations

import json
import sys
import urllib.request
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))

from src.pipeline.hostlock import heavy_lock
from src.pipeline.voicestudio import (
    _http_json,
    decode_wav_bytes,
    ensure_voicestudio_model,
    request_generate_wav,
)

PROJECT_DIR = Path(__file__).resolve().parents[1]
NARRATION_PATH = PROJECT_DIR / "src" / "narration.json"
AUDIO_DIR = PROJECT_DIR / "audio"
VOICESTUDIO_URL = "http://127.0.0.1:3900"

LEAD_IN_SEC = 0.20
INTER_SCENE_GAP_SEC = 0.50
TAIL_HOLD_SEC = 2.80
TARGET_SR = 24000


def _silence_samples(sec: float, sr: int = TARGET_SR) -> np.ndarray:
    return np.zeros(max(0, int(round(sec * sr))), dtype=np.float32)


def _write_pcm16_wav(path: Path, samples: np.ndarray, sr: int = TARGET_SR) -> None:
    arr = np.asarray(samples, dtype=np.float32)
    if arr.ndim > 1:
        arr = arr.mean(axis=1)
    pcm = np.clip(np.round(arr * 32767.0), -32768, 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


def main() -> int:
    data = json.loads(NARRATION_PATH.read_text(encoding="utf-8"))
    voice = data.get("voice", "am_onyx")
    scenes = data["scenes"]
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)

    # Ensure VoiceStudio uses pure silence inside [pause Xms] tags rather than synthetic room tone.
    try:
        req = urllib.request.Request(
            f"{VOICESTUDIO_URL}/api/settings/pause-fill",
            data=json.dumps({"mode": "silence"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="PUT",
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            print("VoiceStudio pause-fill:", resp.read().decode("utf-8"))
    except Exception as exc:
        print(f"warning: pause-fill PUT failed ({exc}); continuing")

    chunks: list[np.ndarray] = [_silence_samples(LEAD_IN_SEC, TARGET_SR)]
    cursor = LEAD_IN_SEC
    scene_records = []

    with heavy_lock("tts", slug=PROJECT_DIR.name):
        ensure_voicestudio_model(VOICESTUDIO_URL, "mlx-audio", "kokoro")
        try:
            for idx, sc in enumerate(scenes):
                sid = sc["id"]
                preset = sc.get("preset", "warm")
                speed = float(sc.get("speed", 1.08))
                tts_text = sc.get("tts_text") or sc["text"]
                display_text = sc["text"]

                wav_bytes, meta, elapsed = request_generate_wav(
                    VOICESTUDIO_URL,
                    tts_text,
                    engine="mlx-audio",
                    voice=voice,
                    language="English",
                    speed=speed,
                    effect_preset=preset,
                    wav_bits="16",
                    seed=100 + idx,
                    paragraph_gap_ms=260,
                    max_chunk_chars=450,
                    crossfade_ms=50,
                    trim_engine_silence=True,
                    pronounce=True,
                )
                samples, sr = decode_wav_bytes(wav_bytes)
                if sr != TARGET_SR:
                    raise RuntimeError(f"Expected {TARGET_SR} Hz from VoiceStudio, got {sr} Hz on {sid}")

                arr = np.asarray(samples, dtype=np.float32)
                if arr.ndim > 1:
                    arr = arr.mean(axis=1)

                clip_path = AUDIO_DIR / f"{sid}.wav"
                _write_pcm16_wav(clip_path, arr, sr)
                speech_dur = len(arr) / sr

                start_sec = round(cursor, 3)
                speech_end_sec = round(cursor + speech_dur, 3)
                chunks.append(arr)
                cursor += speech_dur

                gap = TAIL_HOLD_SEC if idx == len(scenes) - 1 else INTER_SCENE_GAP_SEC
                chunks.append(_silence_samples(gap, TARGET_SR))
                cursor += gap
                scene_end_sec = round(cursor, 3)

                scene_records.append({
                    "id": sid,
                    "title": sc.get("title", sid),
                    "file": f"{sid}.wav",
                    "clip_path": f"audio/{sid}.wav",
                    "preset": preset,
                    "scene_speed": speed,
                    "start_time_sec": start_sec,
                    "end_time_sec": speech_end_sec,
                    "start_sec": start_sec,
                    "end_sec": scene_end_sec,
                    "speech_start_sec": start_sec,
                    "speech_end_sec": speech_end_sec,
                    "pause_after_sec": gap,
                    "duration_sec": round(speech_dur, 3),
                    "text": display_text,
                    "tts_text": tts_text,
                })
                print(
                    f"  {sid}: preset={preset:9s} speed={speed:.2f} "
                    f"speech={speech_dur:5.2f}s span={start_sec:5.2f}-{scene_end_sec:5.2f}s "
                    f"(api {elapsed:.2f}s)"
                )
        finally:
            try:
                flush = _http_json(
                    f"{VOICESTUDIO_URL}/system/flush-memory?unload_model=true",
                    method="POST",
                )
                print("VoiceStudio memory flushed:", flush)
            except Exception as exc:
                print("warning: VoiceStudio flush failed:", exc)

    # First scene owns 0.0..scene_end_sec (visual lead-in 0..LEAD_IN_SEC is part of s1).
    scene_records[0]["start_sec"] = 0.0

    full_audio = np.concatenate(chunks)
    full_path = AUDIO_DIR / "narration-full.wav"
    _write_pcm16_wav(full_path, full_audio, TARGET_SR)
    total_sec = round(len(full_audio) / TARGET_SR, 3)

    # Deliberately omit top-level "speed" so narration.status() returns "unknown" and
    # `studio.py build` preserves this VoiceStudio track rather than overwriting with Kokoro.
    timeline = {
        "provider": "voicestudio",
        "engine": "mlx-audio/kokoro",
        "voice": voice,
        "sample_rate": TARGET_SR,
        "lead_in_sec": LEAD_IN_SEC,
        "inter_scene_gap_sec": INTER_SCENE_GAP_SEC,
        "tail_hold_sec": TAIL_HOLD_SEC,
        "total_duration_sec": total_sec,
        "scenes": scene_records,
    }
    (AUDIO_DIR / "timeline.json").write_text(json.dumps(timeline, indent=2) + "\n", encoding="utf-8")

    with wave.open(str(full_path), "rb") as w:
        assert w.getnchannels() == 1 and w.getsampwidth() == 2 and w.getframerate() == TARGET_SR
    print(f"Wrote {full_path} ({total_sec:.2f}s, 16-bit 24kHz mono PCM) and audio/timeline.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
