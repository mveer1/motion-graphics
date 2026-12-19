---
name: voice-studio-use
description: Use the local VoiceStudio FastAPI server (127.0.0.1:3900) for speech synthesis, voice cloning/design, pronunciation glossaries, multi-speaker dialogues, word timestamps, audio cleanup, and 8 GB Mac memory management across Motion Lab video workflows.
version: 0.1.0
---

# VoiceStudio Use

Local speech server at `http://127.0.0.1:3900` (v0.5.9-beta.12, AGPL-3.0 app; loopback needs no auth, remote requires `Authorization: Bearer <OMNIVOICE_API_KEY>` or `xi-api-key` on `/elevenlabs/*`). **Never rely on the server's active default**: pin engine and model explicitly before synthesizing.

## 1. Preflight, Engine Pinning & Installed State

Check `GET /health` (`200 {"status":"ok"}`, `503` during startup), `GET /engines` (fast `@inventory_only` — **avoid `GET /engines/asr` and `GET /system/asr-backends`**, which run blocking probes and can time out), and `GET /models` (`"installed": true` + `"license_acceptance": {"accepted": true}`). If `http://127.0.0.1:3900` is unreachable/offline, try starting the VoiceStudio backend in the background by running `voicestudio voices list` in the terminal, then re-check `GET /health`.

| Engine ID | Model / Weights | Disk State (M2) | License / Commercial | Best For |
|---|---|---|---|---|
| `mlx-audio` (`kokoro`) | `mlx-community/Kokoro-82M-bf16` | **Installed** (0.15 GB) | Apache-2.0 (**Yes**) | **8 GB Mac default** (`apple-silicon-8gb`): 54 voices, 8 langs, 24 kHz MPS |
| `mlx-audio` (`voxcpm2`) | `mlx-community/VoxCPM2-8bit` | **Installed** (3.3 GB) | Apache-2.0 (**Yes**) | **16 GB Mac default** (`apple-silicon-16gb`): profile/instruct voice synthesis (e.g. `profile_id="demo0001"`), 24 kHz WAV |
| `mlx-audio` (alt models) | `csm-1b-8bit`, `qwen3-tts`, `qwen3-tts-base`, `dia`, `chatterbox`, `melotts`, `outetts` | Not installed | Mixed (`outetts` NC, `chatterbox` unknown) | Multi-model Apple Silicon TTS after download via Model Catalogue |
| `omnivoice` | `k2-fsa/OmniVoice` (`min_vram_gb: 6.0`) | **Not installed** (2.4 GB) | CC-BY-NC (**No**, `accepted: false`) | Non-commercial cloning, Voice Design, 600+ langs, `[laughter]`/`[sigh]`, `duration` target |
| `kittentts` | `KittenML/kitten-tts-mini-0.8` | Lazy download (~80 MB) | Commercial (`accepted: true`) | CPU-only ultra-light English fallback (8 voices `expr-voice-{2..5}-{m,f}`) |
| `mlx-whisper` / `parakeet-mlx` | `whisper-large-v3-mlx`, etc. | **Not installed** | Commercial (`accepted: true`) | `/v1/audio/transcriptions` returns **409** until an ASR model is installed |
| `moss-soundeffect` | `OpenMOSS-Team/MOSS-SoundEffect-v2.0` | **Unsupported** (CUDA only) | — | Unavailable on macOS; keep `sfx-openverse.py` + `earshot` |

**Pin Kokoro before every pipeline run** (the server's active backend/model can drift to `kittentts` or an uninstalled `mlx-audio` model like `MeloTTS`):

```bash
curl -sf -X POST http://127.0.0.1:3900/engines/select \
  -H 'Content-Type: application/json' \
  -d '{"family":"tts","backend_id":"mlx-audio","model_id":"kokoro"}'
```

## 2. Primary Synthesis: `POST /generate`

Use `POST /generate` (form-encoded / multipart) for all Motion Lab narration. Unlike `/v1/audio/speech`, it handles unlimited text, SSML-lite, `[pause]`, paragraph gaps, effect chains, 16-bit WAV, and exact timing headers (`X-Audio-Duration`, `X-Gen-Time`, `X-Audio-Id`, `X-Audio-Path`, `X-Seed`, `X-OmniVoice-Dropped-Chunks`, `X-OmniVoice-Routing`).

| Parameter | Default | Range / Values | Notes & How to Set |
|---|---|---|---|
| `text` | required | unlimited (NFC) | Supports `[pause]`, SSML-lite, `[[term\|rep]]`, `[Word](/ipa/)` (Kokoro EN) |
| `engine` | active | `"mlx-audio"`, `"omnivoice"`, `"kittentts"` | Always pass explicitly (e.g. `"mlx-audio"`) |
| `preset_voice` | `af_heart` | 54 Kokoro IDs; 8 KittenTTS IDs | **Single ID only** (comma blends return **422**) |
| `language` | `None` (`Auto`) | `"en"`, `"English"`, ISO 639, `"Auto"` | **Always pass explicit language (e.g. `"en"`).** Omitting/`"Auto"` disables `normalize_for_tts` AND skips language-scoped `/pronunciation` rules |
| `profile_id` | `None` | saved profile ID | Use on cloning/design engines (`omnivoice`, `qwen3-tts-base`, `csm`, `voxcpm2`); **422** on `mlx-audio` (`kokoro`) and `kittentts` |
| `ref_audio` / `ref_text` | `None` | audio upload / transcript | One-shot clone; omitted `ref_text` auto-transcribes if ASR installed & clip <= `20s` |
| `instruct` | `None` | closed tags (`omnivoice`) or prose (`qwen3-tts`) | E.g. `"male, middle-aged, low pitch, british accent"`; use `/design/describe` to map prose |
| `speed` | `1.0` | float (`0.88–1.15` in Motion Lab) | Combines multiplicatively with `[slow]`/`[fast]`/`[emphasis]` |
| `effect_preset` | `"broadcast"` | `broadcast`, `podcast`, `raw`, `warm`, `bright`, `cinematic` | `broadcast` = 80 Hz HPF + 400 ms leveler + gentle shelf + -1 dB limiter; `podcast` = -40 dB gate + 4:1 comp + mid boost; `raw` = bypasses ALL DSP & edge trim; `warm`/`cinematic` add reverb |
| `wav_bits` | `"16"` | `"16"`, `"24"`, `"32"` | Keep `"16"` for Motion Lab 24 kHz PCM16 pipeline |
| `seed` | random | int32 (`0..2^31-1`) | Returned in `X-Seed`; save in `audio/timeline.json` for deterministic scene edits |
| `max_chunk_chars` | `800` | `>=0` (`0` disables chunking) | Sentence-boundary splitter; auto-scales down ~2.5x for CJK/dense scripts |
| `crossfade_ms` | `50` | `0..1000` | Crossfade between `max_chunk_chars` pieces |
| `paragraph_gap_ms` | `0` | `0..5000` (cap 15 min total) | Silence inserted at blank lines (`\n\n`); overridden if explicit `[pause]` sits there |
| `trim_engine_silence` | `false` | bool | Set `true` when using `[pause]`/`paragraph_gap_ms` so gaps are exact (strips 50 ms edge margin at -50 dBFS per chunk/span) |
| `pronounce` | `true` | bool | Applies `/pronunciation` `"respelling"` DB rules + inline `[[...]]` |
| `stream` | `false` | bool | `true` returns NDJSON (`start` -> `chunk` PCM16 b64 -> `warning` -> `done`), giving **each chunk its own timeout budget** while saving the identical WAV |
| `num_step` / `guidance_scale` | tier / `2.0` | `1..512` / `>0` | `omnivoice` only (`fast`=8, `balanced`=16, `quality`=32, `max`=64); also `duration` (single unsplit span only), `t_shift`, `layer_penalty_factor`, `position_temperature`, `class_temperature`, `denoise`, `postprocess_output` |
| `emo_text` / `emo_alpha` / `emo_vector` | `None` | string / `0..1` / 8-float JSON | `indextts2` only (**422** on other engines); `emotion` accepts Stories direction |

```python
import urllib.parse, urllib.request
data = urllib.parse.urlencode({
    "text": "Attention [[weights|waits]] [pause 400ms] scale [slow]quadratically[/slow].",
    "engine": "mlx-audio", "preset_voice": "am_michael", "language": "en",
    "speed": "1.05", "effect_preset": "broadcast", "wav_bits": "16",
    "trim_engine_silence": "true", "seed": "42",
}).encode()
with urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:3900/generate", data=data), timeout=300) as r:
    dur_s, seed, audio_id = float(r.headers["X-Audio-Duration"]), r.headers["X-Seed"], r.headers["X-Audio-Id"]
    wav_bytes = r.read()
```

## 3. Use-Case Parameter Matrix for Motion Lab

| Motion Lab Use Case | Endpoint & Engine | Voice / Conditioning | Speed & Pacing | Effect & Join Settings | Special Rules / Watchouts |
|---|---|---|---|---|---|
| **Tech / Explainer** (`short`, `mid`) | `POST /generate`, `mlx-audio` (`kokoro`) | `af_bella`, `af_sarah`, `am_echo`, `am_michael` (never `am_adam` per `MGT-007`) | `1.10–1.15` (short/recap), `0.90–0.95` (`[slow]` on turns) | `effect_preset="broadcast"`, `trim_engine_silence=true`, `wav_bits="16"` | Pass `language="en"`; use `[[term\|say]]` or Misaki `[ReLU](/ˈɹɛluː/)` |
| **Documentary / Finance** (`mid`, `long`) | `POST /generate`, `mlx-audio` (`kokoro`) | `am_michael` or `bm_george` | `0.96–1.05`; `paragraph_gap_ms=450–650` | `effect_preset="podcast"` or `"broadcast"`, `stream=true` for >1500 chars | Budget <=24–27 words / 10 s; save `X-Seed` per scene |
| **Mythic Tales** (`mythic-tales`) | `POST /generate`, `mlx-audio` (`kokoro`) | `bm_fable` or `bm_george` (storyteller) | `0.95–1.00`; `[pause 500ms]` at breath beats | `effect_preset="warm"` (subtle 6% room) or `"broadcast"` | Keep Sanskrit/Greek/Norse respellings in `/pronunciation` or `[[...]]`, real spelling in captions |
| **Sinew / Tibi Fitness** (`fitness`) | `POST /generate`, `mlx-audio` (`kokoro`) | `am_michael` (`1.05`) or locked `omnivoice` profile (NC only) | `1.00–1.05`; `[slow]` for anatomy cues | `effect_preset="podcast"` (punchy close-mic, no reverb) | Keep `am_michael` for commercial releases; strip markup before `captions.js` |
| **Multilingual** (`hi`, `es`, `fr`, `pt`, `it`, `ja`, `zh`) | `POST /generate`, `mlx-audio` (`kokoro`) | Native preset (`hf_alpha`, `ef_dora`, `ff_siwis`, `pf_dora`, `if_sara`, `jf_alpha`, `zf_xiaobei`) | `1.00` (match native cadence) | `language` = target code (`"hi"`, `"pt-BR"`, `"ja"`, `"zh"`) | `omnivoice` (600+ langs) or `voxcpm2` (30 langs, **48 kHz** -> resample to 24 kHz) if outside Kokoro's 8 langs |
| **Multi-Speaker Dialogue** | `POST /elevenlabs/v1/text-to-dialogue?output_format=wav_24000` | `inputs: [{"text":..., "voice_id":...}]` (<=50 turns, <=4096 chars total) | `model_id="mlx-audio"` | Inserts 250 ms turn gap & trims edges automatically | Or `POST /audiobook` with `[voice:NAME]` + `voice_map` for >4096 chars |
| **Long-Form Chapters** (5–12 min) | `POST /generate` per scene (or `POST /audiobook`) | Same `preset_voice` + `seed` across chapters | `paragraph_gap_ms=600`, `line_gap_ms=250` (`/audiobook`) | `loudness="podcast"` or `"acx"` on `/audiobook`; `.m4b` / `.mp3` | Per-scene `POST /generate` preserves `audio/timeline.json` partial caching |
| **Character Clone / Design** (NC / local R&D) | `POST /profiles` + `POST /generate`, `omnivoice` (after download) | `kind="clone"` (5–20 s clean WAV) or `kind="design"` via `/design/describe`, then `/profiles/{id}/lock` | `num_step=16` (balanced) or `32` (quality); avoid `64` on 8 GB M2 | Pass `profile_id` + locked `seed`; optional `duration` on single unsplit span | **CC-BY-NC weights**; `omnivoice` supports 13 inline tags (`[laughter]`, `[sigh]`, `[question-en]`, etc.) |
| **Word Timestamps / Captions** | `POST /v1/audio/transcriptions` (after ASR model install) | `response_format="verbose_json"`, `timestamp_granularities[]="word"`, `"segment"` | — | Alt: `/elevenlabs/v1/text-to-speech/{id}/with-timestamps` (char alignment; falls back to `X-OmniVoice-Alignment: estimated`) | Currently **409** until an ASR model (`whisper-large-v3-mlx` / `parakeet-tdt-0.6b-v3`) is downloaded |

## 4. Inline Markup, Normalization & Pronunciation Rules

1. **Markup Precedence** (`[pause]` -> SSML-lite -> `paragraph_gap_ms`):
   - `[pause]` (`350 ms`), `[pause 500ms]`, `[pause 1.5s]` (case-insensitive, clamped `0..10000 ms`). Replaces a blank-line gap at the same spot.
   - SSML-lite (`<=500` tags, nestable, innermost wins): `[slow]` (`x0.85`), `[fast]` (`x1.15`), `[emphasis]` (`x0.92`), `[spell]` (spaces out Unicode grapheme clusters, e.g. `[spell]API[/spell]` -> `"A P I"`).
   - **Scope limit**: Markup works on `POST /generate`, `POST /audiobook`, and MCP `generate_speech`; **`POST /v1/audio/speech` and `/elevenlabs/*` speak tags literally!**
2. **Pronunciation Glossary (`/pronunciation`) & Inline Overrides**:
   - `POST /pronunciation` accepts `{term, replacement, type, language, enabled, profile_id}` (`*` global, ISO/name language scope, voice `profile_id`). Precedence: global -> language -> voice -> voice+language -> inline `[[term|replacement]]` or `[[replacement]]`.
   - **Gotcha**: `type="ipa"` and `type="cmu"` rows save in DB **but are inert at synthesis in v0.5.9-beta.12** — always use **`type="respelling"`**, or pass inline Misaki IPA `[Word](/ˈɪpə/)` directly to Kokoro English (`mlx-audio`).
   - Test substitutions without loading models via `POST /pronunciation/test`.
3. **Text Normalization Gaps vs Repo Preprocessor**:
   - When `language` is set, VoiceStudio strips Markdown `*`/`_`, fixes entities/control chars, caps punctuation repeats (`!!!!` -> `!!!`), and expands simple USD (`$5`, `$5.50`), clock times (`14:30`), ordinals (`1st`), `%`, decimals, years (`1500–2099`), and `Dr./Mr./vs./etc./e.g./i.e.`.
   - **VoiceStudio does NOT expand**: currency magnitudes (`$2.4T`, `$500M`, `€50`, `₹100`), multipliers (`3x`), fractions (`1/L`, `3/4`), technical units (`15ms`, `60fps`, `24kHz`), `--` -> `—`, or `...` -> `…`. Keep a client-side pre-pass (or `[[...]]` / glossary) for those before sending to `/generate`.
4. **Caption Hygiene**: Strip `[pause ...]`, `[/?(slow|fast|emphasis|spell)]`, and map `[[display|spoken]]` / `[Word](/ipa/)` back to display text when building `src/captions.js` and `audio/words.json`.

## 5. Additional Endpoints, Tools, CLI & MCP

- **Audio Tools & QA**: `GET /audio/{id}.wav|mp3|ogg|opus`, `GET /audio/{id}/quality` (local signal metrics), `POST /clean-audio` (Demucs vocal isolation -> 24 kHz mono WAV for mic cleanup before cloning), `POST /tools/normalize-speech` (`target_dbfs` `-24..-1`), `POST /convert` (speech-to-speech or transcribe+respeak with `match_duration=true`), `POST /tools/probe` (`ffprobe` JSON), `POST /tools/incremental` (hash-based regen planner), `POST /tools/direction` (offline heuristic -> `instruct_prompt`, `rate_bias`), `POST /tools/rate-fit` (requires configured LLM; currently `off` -> `no-llm`).
- **Voice Management**: `GET/POST/PUT/DELETE /profiles`, `POST /profiles/{id}/lock`, `POST /profiles/{id}/unlock`, `GET /personalities` (13 presets), `GET /archetypes` (1,126 voices) + `POST /archetypes/{id}/use`, `POST /design/describe` (maps prose to closed Gender/Age/Pitch/Style=`whisper`/10 EnglishAccents/12 ChineseDialects + returns `unmatched` tokens), `POST /personas/export/{id}` & `/personas/import`.
- **OpenAI & Streaming**: `POST /v1/audio/speech` (`<=4096` chars; accepts `model="mlx-audio"`, `response_format="wav"|"pcm"|"mp3"|"opus"|"aac"|"flac"`, `stream_format="audio"|"sse"`; **warning**: OpenAI voice names `alloy/echo/fable/nova/onyx/...` map to engine default, while `am_michael,am_adam` performs unweighted `mx.mean` on Kokoro); `WS /ws/tts` (JSON -> 24 kHz PCM16 stream, `<100 ms` TTFA); `WS /v1/audio/transcriptions/stream`.
- **Audiobooks, Dubbing, ASR & Platform Extras**: `POST /audiobook` (with `/plan`, `/import` for `.txt/.md/.epub/.pdf`, `/resume/{job_id}`), `/dub/*` & `/batch/*` (video dubbing, `/glossary/{project_id}`, `/tools/video-context/{job_id}`, `argos`/`nllb` translation, `/engines/diarisation`), `/transcribe` & `/v1/audio/translations`, `/gallery/*`, `/project-bundles/*`, `/watermark/detect`, `/calls/*`.
- **CLI & MCP**:
  - CLI (`~/.local/bin/voicestudio`): great for ops (`status`, `engines list`, `engines select`, `models`, `pronunciation`, `voices`, `audio clean`). Running `voicestudio voices list` also starts the VoiceStudio API backend in the background if it is not already running (use `voicestudio stop` to stop a CLI-started background server when finished). **`voicestudio speak --voice <id>` requires a profile ID/name and lacks `effect_preset`, `paragraph_gap_ms`, `trim_engine_silence`, and `wav_bits`**.
  - MCP (`POST /mcp` or `python -m backend.mcp_shim`): exposes `generate_speech`, `list_voices`, `list_personalities`, `list_languages`, `transcribe`, `check_health`, `clone_voice`, `describe_voice`, `design_voice` (`generate_speech` uses `profile_id`, not Kokoro `preset_voice` or `effect_preset`).

## 6. Apple Silicon Memory Discipline & Repo Rules

> **Authority Notice:** `voice-director` is the single authoritative skill for choosing narration voice presets, resolving host device defaults (`8 GB -> kokoro`, `16 GB -> voxcpm2`), and running synthesis (`scripts/build-audio.py` or `.claude/skills/voice-director/scripts/synth-and-measure.py`) with VoiceStudio primary and local Kokoro fallback. Use this skill as the VoiceStudio API reference.

1. **Memory & Host Lock**: On 8 GB M2, keeping `kokoro` warm leaves ~1.3–1.4 GB free; on 16 GB M2, keeping `voxcpm2` (`3.3 GB`) warm leaves much less headroom for Chromium/Blender renders (`idle_timeout_seconds: 900`). Wrap synthesis in `heavy_lock("tts")`, enable `PUT /api/settings/perf/offload-after-generation` `{"enabled": true}`, and call `POST /system/flush-memory?unload_model=true` at the end of `build-audio.py` **before** HyperFrames/Chromium or Blender runs.
2. **Clean Pauses & Disk**: Set `PUT /api/settings/pause-fill` `{"mode": "silence"}` (never `"room_tone"`) so `run-qa-gates.sh` and `earshot` silence checks stay deterministic. Cap output retention (`PUT /api/settings/history-retention` `{"cap": 200}`) — `cap: 0` is unlimited.
3. **Sample Rate, IPA & Watermark**: Verify and resample `POST /generate` audio to **24,000 Hz 16-bit mono PCM WAV** when an engine outputs 48 kHz (`voicestudio.py` handles this automatically; `voxcpm2` accepts `profile_id` + `instruct` and returns `24000 Hz` `audio/wav` when `wav_bits="16"`). Strip `[Word](/ipa/)` Kokoro markup before sending text to non-Kokoro models such as `voxcpm2`. Check `GET /watermark/status` (`invisible_enabled: false` by default).
4. **Timeline Cache Key**: Record `provider`, `model_id`, `model_repo`, `voice_preset`, `effect_preset`, `profile_id`, `seed`, `fallback_used`, and `tts_text` in `audio/timeline.json` so single-scene edits re-synthesize deterministically and any Kokoro fallback is visibly flagged.
