---
name: voice-director
description: Authoritative narration director for Motion Lab. Owns voice preset selection (specs/voice-presets.json), host-dependent VoiceStudio model defaults (8 GB Mac -> kokoro, 16 GB Mac -> voxcpm2 via specs/host-profiles.json), TTS execution (VoiceStudio primary with local Kokoro fallback and mandatory user fallback notice), phonetics/IPA rules, word pacing, and silence buffers.
---

# Voice Director (Authoritative Narration & TTS Controller)

You are the **single authoritative skill** for narration voice preset selection, device-dependent TTS configuration, speech synthesis execution, pacing, and phonetic direction across Motion Lab.

## Authority & Ownership
- **Preset & Voice Authority**: Choose narration presets from [`specs/voice-presets.json`](../../../specs/voice-presets.json) based on brief/project `category`, `style_template`, or creative tone. Consult [`specs/voicestudio-storytelling-presets.json`](../../../specs/voicestudio-storytelling-presets.json) for `mythic-tale` films.
- **Host-Dependent Default Engine**: Both 8 GB and 16 GB defaults use local **VoiceStudio** (`http://127.0.0.1:3900`, resolved via [`specs/host-profiles.json`](../../../specs/host-profiles.json) and `src/pipeline/hostprofile.py`):
  - **8 GB Mac (`apple-silicon-8gb`)**: VoiceStudio `mlx-audio` / `kokoro` (`mlx-community/Kokoro-82M-bf16`), `24000 Hz` mono WAV. Single preset voice IDs only (`MGT-003`).
  - **16 GB Mac (`apple-silicon-16gb`)**: VoiceStudio `mlx-audio` / `voxcpm2` (`mlx-community/VoxCPM2-8bit`), driven via `profile_id` (e.g. `demo0001`) and/or style `instruct` (`24000 Hz` WAV, auto-resampled if an engine emits 48 kHz).
- **Mandatory Fallback & User Notification Rule**: Primary execution (`scripts/build-audio.py` and `.claude/skills/voice-director/scripts/synth-and-measure.py`) calls the VoiceStudio API first.
  - **Starting VoiceStudio when offline**: If the VoiceStudio API (`http://127.0.0.1:3900`) is not available or unreachable, try starting it first by running `voicestudio voices list` in the terminal (which starts the VoiceStudio backend in the background if it is offline), verify `GET http://127.0.0.1:3900/health` responds `ok`, and then run (or re-run) synthesis instead of settling for fallback.
  - If VoiceStudio remains offline, unreachable, disabled, or errors (unless `--no-fallback` or `audio.allow_fallback: false` is set), scripts automatically fall back to local Python Kokoro TTS (`src/pipeline/tts.py` / `kokoro-smart-tts-skill`).
  - Whenever fallback triggers, scripts print a prominent `FALLBACK NOTICE` banner and record `fallback_used: true` + `fallback_reason` in `audio/timeline.json` (and JSON stdout), and `studio.py validate` emits a warning.
  - **You MUST explicitly inform the user in your response whenever `fallback_used` is true** (do not silently ignore the fallback).

## Quick References
- **Unified Preset Catalogue**: [`specs/voice-presets.json`](../../../specs/voice-presets.json)
- **Host Hardware Profiles (`default_tts`)**: [`specs/host-profiles.json`](../../../specs/host-profiles.json) & [`src/pipeline/hostprofile.py`](../../../src/pipeline/hostprofile.py)
- **Voice Personas & Model Notes**: [voices reference](references/voices.md)
- **IPA & Phonetics Dictionary**: [phonetics reference](references/phonetics.md)
- **Primary Project Synthesizer**: [`scripts/build-audio.py`](../../../scripts/build-audio.py) (invokes [`src/pipeline/narration.py`](../../../src/pipeline/narration.py) + [`src/pipeline/voicestudio.py`](../../../src/pipeline/voicestudio.py) + fallback [`src/pipeline/tts.py`](../../../src/pipeline/tts.py))
- **Host-Locked CLI Wrapper**: `python3.12 scripts/session-guard.py audio <slug>`
- **Single-Clip Synth & Measure Tool**: [synth-and-measure.py](scripts/synth-and-measure.py)
- **VoiceStudio HTTP API Reference**: `voice-studio-use` skill (API mechanics, markup, glossaries, memory flushing)
- **Local Fallback Prosody Helper**: `kokoro-smart-tts-skill` (used as fallback preprocessing/smart-prosody engine)
- **Example Narration JSON**: [narration-sample.json](examples/narration-sample.json)
- **Learned Principles (`MGL-003`, `MGL-008`)**: Consult [`docs/motion-graphics-principles.md`](../../../docs/motion-graphics-principles.md) before voicing a film so pacing, pause rules, and past learnings are consistently applied.

## Operating Instructions

1. **Select Preset & Resolve Host Config First**:
   - Pick the preset ID from `specs/voice-presets.json` (`technical-explainer`, `documentary`, `conversational`, `academic`, `storytelling`, `energetic`, `fitness`, `mythic`) matching `project.json` `audio.voice_preset`, `category_defaults`, or `style_template_defaults`. Record `voice_preset` (and any explicit `provider`, `model`, `voice`, `profile_id`, `instruct`, `effect_preset`, `fallback_voice`) in `project.json` -> `audio`.
   - **Never** pick `am_adam` (or `am_adam` blends) for new films (`MGT-007` retired); prefer `am_michael`, `af_bella`, `bf_emma`, `bm_george`, `am_echo`, `am_onyx`, `bm_fable`, or `af_nova`, or `voxcpm2` `profile_id` / `instruct` on 16 GB Macs.
   - Use **one** consistent voice identity across all scenes of a film (`MGT-003`).
2. **Execute Synthesis via Authoritative Entrypoints (Under Host Lock)**:
   - If the VoiceStudio API (`http://127.0.0.1:3900`) is not running or unreachable (or synthesis falls back with `fallback_used: true` because VoiceStudio could not connect), try starting it by running `voicestudio voices list` in the terminal, then run or re-run synthesis. (If VoiceStudio was started headless via CLI, `voicestudio stop` stops it later when finished.)
   - For projects: run `python3.12 scripts/session-guard.py audio <slug>` (or `python3.12 scripts/build-audio.py <slug> --voice-preset <id>`). Check `timeline.json` and stdout: if `fallback_used` is true, notify the user clearly why VoiceStudio fell back to Kokoro.
   - For standalone tests/clips: run `python3.12 .claude/skills/voice-director/scripts/synth-and-measure.py --text "..." --preset <id> --out clip.wav`.
   - Pass `--no-fallback` (or set `audio.allow_fallback: false`) when VoiceStudio is strictly required and silent fallback must fail loudly instead.
   - Keep VoiceStudio unloaded after a batch (`POST /system/flush-memory?unload_model=true` — automatic in `build-audio.py` unless `--keep-loaded` is passed) so Chromium/Blender renders have full RAM headroom.
3. **Phonetics, IPA & Dual-Text Handling**:
   - Store viewer-facing caption words in `text` (and `caption_text` / `display` if different) and put pronunciation markup only in `voice_text` so phonetics never leak into on-screen captions.
   - Bracket IPA `[Word](/ipa/)` works natively in Kokoro (`kokoro` on VoiceStudio 8 GB and local Kokoro fallback). When synthesizing on non-Kokoro models such as `voxcpm2` (16 GB default), `voicestudio.py` automatically strips `[Word](/ipa/)` back to plain `Word` and prefers plain phonetic respellings (use plain phonetic `voice_text` when cross-device portability matters).
4. **Silence Buffers & Deliberate Pauses (`MGL-003`)**: Insert explicit `0.5s` silence pauses (`pause.wav` or configured `inter_scene_pause_sec`) between scene narration clips to avoid jarring transitions, and build in deliberate pauses around key concepts, turns, and dense explanations (via punctuation, split beats, or short silence inserts) so the viewer has breathing room to understand without feeling rushed.
5. **Duration-First Invariant**: Always measure exact audio duration (via `ffprobe` / `timeline.json` `duration_sec` / `end_sec`) **before** authoring GSAP keyframes or scene choreography. Never guess speech lengths.
6. **Per-Scene Pacing & Slower Voice Beats (`MGL-003`)**: Set global `speed` from the chosen preset (typically `0.98–1.15`) and apply the story-writer's per-scene `speed` map in `narration.json` when slow-down beats are needed for proofs, dramatic reveals, or heavy technical mechanisms (`0.90–1.0x`), tuning only within each scene's pace band while preserving deliberate pauses.
7. **Word Budgets & Measured Clip Budget Check**: Respect each preset's `words_per_10s_max` (`24–33` words per 10 s depending on preset). After synthesis, verify that every measured clip duration + `0.5s` buffer fits inside the scene's visual/chapter budget (`studio.py validate <slug>`).
8. **Mobile / Portrait Simplification**: For `9:16` short-form projects, use shorter declarative clauses, crisp pauses, and fewer parenthetical asides so rapid word-level captions stay legible in the safe zone.
9. **Respellings Out of Captions & Script Review**: Never edit story meaning silently. Inspect the full timed narration sheet with `python3.12 scripts/studio.py script <slug>`. Whenever narration wording (not just phonetic `voice_text`) must change for cadence or timing, hand back to the `story-writer` subagent for a `review` pass before re-synthesizing changed scenes.
10. **Word-Level Captions & Beat Snapping**: After synthesis succeeds, run `python3.12 scripts/studio.py captions <slug> --timing words` and consult `python3.12 scripts/studio.py words <slug>` so HyperFrames visual beats snap directly to measured spoken word timestamps.
