# Production Report — How Hamstrings Workouts Actually Work (`hamstrings-training-guide`)

- **Execution mode:** `automate=true` (no HITL pauses; principle-backed autonomous decisions recorded below)
- **Session isolation:** `/parallel-session` git worktree at `.worktrees/hamstrings-training-guide` (branch `session/hamstrings-training-guide`)
- **Format & Specs:** Landscape (`1280×720`), `30 fps`, Mid-form (`2–3 mins`, measured `150.30s` narration / `154.3s` total duration = `4629 frames @ 30fps`), `sinew-lab` / `body-lab v3`, voice `am_michael @ 1.05x` (`voice_preset: "fitness"`), **low BGM volume** (`bed_under_voice_db=22.0` pre-mux -> measured `voice_rms_db = -25.0 dBFS`, `bgm_rms_db = -41.4 dBFS`, `menu-playful` CC BY 4.0, `61` tactile SFX events peaking at `0.16`, ~20–26 dB below speech post-mux per user request & `MGL-011`)

## Measured Audio & Sync Results (Completed)
- **Narration (`audio/narration-full.wav`, `audio/timeline.json`):** `150.30s` (`4509 frames @ 30fps`), synthesized via **local Python Kokoro TTS fallback** (`kokoro 0.9.4`, `am_michael @ 1.05x`) because VoiceStudio (`http://127.0.0.1:3900`) is unreachable inside the macOS agent sandbox (`Operation not permitted`). Per `MGT-014`, the user is explicitly notified and may optionally re-run `build-audio.py` locally with VoiceStudio running.
  - `s1`: `0.00s -> 9.60s` (`9.60s`) — The squat-day question
  - `s2`: `10.05s -> 30.18s` (`20.12s`) — Two joints, two jobs
  - `s3`: `30.62s -> 49.40s` (`18.77s`) — Why squats aren't enough
  - `s4`: `49.85s -> 75.20s` (`25.35s`) — Hip hinge: Romanian deadlift
  - `s5`: `75.65s -> 99.15s` (`23.50s`) — Floor hinge: Conventional deadlift
  - `s6`: `99.60s -> 126.28s` (`26.68s`) — Knee flexion: Seated leg curl
  - `s7`: `126.72s -> 150.30s` (`23.57s`) — Your hamstrings blueprint (`+4.0s` closing pad -> `154.3s` total)
- **BGM & SFX (`audio/bgm.wav`, `audio/sfx.wav`):** Generated via `sinew_sound.py` (`voice_rms_db: -25.0 dBFS`, `bgm_rms_db: -41.4 dBFS`, track `menu-playful` CC BY 4.0, `61` SFX events, `sfx_peak: 0.16`).
- **Synced Files:** `src/cues.js`, `storyboard.json`, `project.json` (`duration_sec: 154.3`), `src/index.html` (`data-duration="154.3"`), `src/captions.js` & `captions/hamstrings-training-guide.vtt` (`29` sentence-level cues; `render-local.command` upgrades to `--timing words --grouping phrase` via `whisper-cli` outside the sandbox).
- **Validation:** `hyperframes lint` -> `0 error(s), 2 warning(s)`; `studio.py validate` -> `[PASS] Project is consistent` (`0` errors).

## Autonomous HITL Gate Resolutions (`automate=true`)
- **HITL-1 (Scope, Form & Evidence Boundary):** Locked `mid` form (`120–180s`), `landscape` (`1280×720`), `gym-bodybuilding` pillar, and `direction-a` (one continuous 3D Sinew corridor across 4 stations: `squat`, `romanian-deadlift`, `deadlift`, `leg-curl`) per `MGL-002`, `MGL-005`, `MGL-009`, `MGL-012`. Locked `do_not_claim` boundaries in `research/dossier.json` (zero EMG percentages, zero "isolates" claims, zero injury-prevention/medical claims, general-education line included per `MGL-010`).
- **HITL-2 (Hook & Direction Selection):** Authored 3 genuinely distinct hook options (`option-a` squat-day question, `option-b` seated-vs-lying MRI reveal, `option-c` two-joint paradox) in `qa/story-review.json`. Selected `option-a` (*"Are heavy squats leaving your hamstrings half-trained?"*, sub-3s opening question) on Truth/Pull/Clear (`MGL-001`, `MGL-004`).
- **HITL-3 (Pre-Implementation Blueprint Sign-Off):** Passed `validate-research.py` (6 claims, 0 errors), `fitness.py dossier` (6 claims, 14 verified sources, 0 errors), `hyperframes lint` (0 errors, 2 non-blocking warnings), and `studio.py validate` (`[PASS] Project is consistent`, 0 errors).
- **HITL-4 (Pre-Render Contact Sheet & Motion Gate):** Audio, BGM, SFX, timeline sync, and validation are complete. Headless Chromium (`frame-review.py`, `studio.py build`) and `whisper-cli` are blocked inside the macOS agent sandbox (`MachPortRendezvousServer: Permission denied`). Run `render-local.command` in regular macOS Terminal to upgrade captions to word-level phrase grouping, capture the 8-frame contact sheet (`frame-review.py`), render `renders/landscape/final.mp4` (`1280×720`, `30 fps`), and run `fitness-qa.py` + `fitness-gates.py`.
- **HITL-5 (Final Audio Listen & Human Accuracy Sign-Off — `MGL-010` Guard):** Human accuracy sign-off (`qa/fitness-signoff.json` for G1 & G3) was **not** fabricated. After running `render-local.command`, listen to `renders/landscape/final.mp4` to verify voice pacing, low BGM balance, and sign off G1 & G3.

## Verified Evidence Summary (`research/dossier.json`)
- **6 claims across 14 verified sources** (Europe PMC REST API, OpenStax A&P 2e §11.6, NLM Catalog NSCA 4e): `openstax-ap2e-11-6`, `escamilla-1998`, `mcallister-2014`, `lee-2018`, `martin-fuentes-2020`, `escamilla-2000`, `escamilla-2002`, `neto-2020`, `maeo-2021`, `li-2002`, `schoenfeld-2017-volume`, `refalo-2023`, `kassiano-2023`, `nsca-essentials-4e`.
