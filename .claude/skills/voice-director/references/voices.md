# Voice Presets, Device Engines & Pacing Reference

This reference mirrors [`specs/voice-presets.json`](../../../../specs/voice-presets.json) and [`specs/host-profiles.json`](../../../../specs/host-profiles.json).

## 1. Host Device Defaults (VoiceStudio First, Kokoro Fallback)

| Host Profile | Condition | Primary Provider / Model | Voice Selection Mechanism | Fallback |
|---|---|---|---|---|
| `apple-silicon-8gb` | Total RAM `< 12 GB` (or `MOTION_LAB_HOST_PROFILE=8gb`) | VoiceStudio `mlx-audio` / `kokoro` (`mlx-community/Kokoro-82M-bf16`) | Single `preset_voice` ID (`am_michael`, `af_bella`, `bf_emma`, `bm_george`, `am_echo`, `am_onyx`, etc.). **No comma blends** (`MGT-003`). | Local Python `kokoro` + prominent `FALLBACK NOTICE` |
| `apple-silicon-16gb` | Total RAM `>= 12 GB` (or `MOTION_LAB_HOST_PROFILE=16gb`) | VoiceStudio `mlx-audio` / `voxcpm2` (`mlx-community/VoxCPM2-8bit`) | `profile_id` (built-in `demo0001` or saved VoiceStudio voice profile) and/or `instruct` voice-design prompt; 24 kHz WAV (auto-resampled if 48 kHz); `[Word](/ipa/)` markup auto-stripped. | Local Python `kokoro` + prominent `FALLBACK NOTICE` |

> **Starting VoiceStudio when offline:** If the VoiceStudio API (`http://127.0.0.1:3900`) is unavailable, try starting it by running `voicestudio voices list` in the terminal before falling back to local Kokoro.

> **Retired Voice (`MGT-007`):** `am_adam` (and legacy `am_adam` multi-voice blends such as `am_adam:0.75,am_michael:0.25`) MUST NOT be used on new films. Use `am_michael` or `am_onyx` instead. Existing legacy tests or archived projects keep compatibility warnings only.

## 2. Unified Voice Presets (`specs/voice-presets.json`)

| Preset ID | Category / Style Routing | Default Speed | Effect Preset | 8 GB VoiceStudio (`kokoro`) | 16 GB VoiceStudio (`voxcpm2`) | Fallback Kokoro Voice | Max Words / 10s |
|---|---|---|---|---|---|---|---|
| `technical-explainer` | `technology`, `science`, `systems-blueprint`, `science-atlas` | `1.12` | `broadcast` | `am_michael` | `profile_id: demo0001` + clear American explainer `instruct` | `am_michael` | `30` |
| `documentary` | `finance`, `news`, `data-ledger`, `news-brief` | `0.98` | `podcast` | `am_michael` | `profile_id: demo0001` + calm documentary `instruct` | `am_michael` | `25` |
| `conversational` | tutorials, UX walkthroughs | `1.03` | `broadcast` | `af_bella` | expressive female guide `instruct` (`profile_id: null`) | `af_bella` | `27` |
| `academic` | `mathematics`, `proof-canvas` | `1.05` | `broadcast` | `bf_emma` | calm analytical British lecturer `instruct` (`profile_id: null`) | `bf_emma` | `27` |
| `storytelling` | `history`, `storytelling`, `chronicle`, `storybook` | `0.98` | `warm` | `bm_george` | rich British narrative `instruct` (`profile_id: null`) | `bm_george` | `24` |
| `energetic` | `9:16` fast shorts / hooks | `1.15` | `broadcast` | `am_echo` | `profile_id: demo0001` + brisk short-form `instruct` | `am_echo` | `33` |
| `fitness` | `fitness`, `body-lab` (Sinew / Tibi) | `1.05` | `podcast` | `am_michael` | `profile_id: demo0001` + plain-spoken coach `instruct` | `am_michael` | `28` |
| `mythic` | `mythology`, `mythic-tale` (pairs with `voicestudio-storytelling-presets.json`) | `1.04` | `warm` | `am_onyx` | `profile_id: demo0001` + calm reverent storyteller `instruct` | `bm_george` | `24` |

## 3. Supported Local Kokoro & VoiceStudio Kokoro Personas
- **American Male (`lang=a`)**: `am_michael` (clear, versatile primary default), `am_onyx` (deep, calm storytelling/mythic), `am_echo` (crisp, energetic).
- **American Female (`lang=a`)**: `af_bella` (warm, expressive), `af_nova` (neutral, bright), `af_heart` / `af_sarah` (conversational alternatives).
- **British (`lang=b`)**: `bm_george` (warm chronicle), `bm_fable` (animated narrative), `bf_emma` (crisp analytical), `bf_isabella` (gentle explainer).

## 4. Word Budget & Pacing Calibration
- At `1.0x`, natural English narration measures roughly `140–155 WPM` (`23–26 words / 10 s`).
- At `1.12x` (`technical-explainer`), effective delivery rises to `~165–175 WPM` (`~28–30 words / 10 s`).
- Leave at least `0.5s` inter-scene silence (`pause.wav`) and `0.3–0.5s` visual settle headroom at scene boundaries before locking GSAP keyframes.
