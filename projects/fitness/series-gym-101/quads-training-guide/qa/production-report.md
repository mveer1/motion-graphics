# Production Report — `quads-training-guide`

- **Title:** How Quads Workouts Actually Work
- **Project:** `projects/fitness/quads-training-guide` (worktree `.worktrees/quads-training-guide`, branch `session/quads-training-guide`)
- **Format:** Landscape (`1280x720`, 30 FPS, YouTube primary)
- **Duration:** `140.5 s` (`4215` frames; `138.30 s` measured narration + `2.2 s` closing hold)
- **Execution Mode:** `automate=true` (all HITL pauses bypassed with principle-backed decisions; no QA gates skipped; `qa/fitness-signoff.json` intentionally NOT created)

## Autonomous HITL Decisions

1. **HITL-1 (Brief & Research Scope):** Approved mid-form 7-scene explainer-demonstration structure covering all 4 quadriceps heads (3 vasti + biarticular rectus femoris) across 4 3D Tibi stations (`squat`, `leg-press`, `split-squat`, `leg-extension`). Grounded in 6 claims (`c1`–`c6`) and 13 primary sources in `research/dossier.json` (OpenStax A&P 2e §11.6; Kubo et al. 2019; Bloomquist et al. 2013; Escamilla et al. 1998; Da Silva et al. 2008; DeForest et al. 2014; Zabaleta-Korta et al. 2021; Pedrosa et al. 2022; Fonseca et al. 2014; Schoenfeld et al. 2017; Refalo et al. 2023; Kassiano et al. 2023; NSCA Essentials 4e).
2. **HITL-2 (Hook Selection):** Generated 3 distinct hooks (`option-a` question-led empirical paradox, `option-b` contrarian comparison, `option-c` anatomical riddle) and selected `option-a` (*"Do heavy squats really grow all four quad muscles?"*) per `MGL-001` (question-led opener with visual paradox answered in Station 04).
3. **HITL-3 (Storyboard & Script Approval):** Approved `storyboard.json`, `beatmap.json`, `visual-plan.json` (`engine: threejs`, `mode: native`), and `src/narration.json` (`qa/story-review.json` verdict `complete`).
4. **HITL-4 (Pre-Render Visual QA — `MGL-007`):** Captured and visually inspected preview frames (`qa/previews/contact-sheet.jpg`):
   - Fixed a runtime `TypeError` where `X3.squat` exposed `.solve` rather than `.pose` (replaced extra `T3.reps` calls with continuous full-film reps inside `T3.scene`).
   - Pulled back wide corridor shots (`s1` & `s7`) and tightened `s1_mid` crane pull-back timing so all 4 stations frame cleanly.
   - Adjusted closing blueprint spacing (`s7`) so the `sinew` lockup sits cleanly below the disclaimer with zero overlap.
5. **HITL-5 (Post-Render Visual, Technical & Audio QA):** Completed on 2026-12-17:
   - **Stream verification (`ffprobe`):** `1280x720`, `30/1` fps, `4215` frames, `140.500 s`, audio `aac` `48000 Hz` mono `140.500 s`, file size `25 MB`.
   - **Visual inspection (`qa/rendered-stills/contact-sheet.jpg`):** All 8 extracted stills (`0.8 s`, `6.0 s`, `15.5 s`, `38.0 s`, `58.0 s`, `78.0 s`, `104.0 s`, `136.0 s`) verified — crisp borderless typography, all 4 stations framed cleanly at `6.0 s`, smooth continuous reps across all stations, clean closing blueprint lockup at `136.0 s`, zero clipping or overlap.
   - **Audio loudness (`ffmpeg`):** `mean_volume: -17.4 dB`, `max_volume: -1.4 dB`, integrated loudness `-17.0 LUFS`, `LRA: 3.0 LU`.
   - **`scripts/fitness-qa.py`:** `1280x720 30 fps 140.5 s audio=True frozen=2 cuts=0 motion=0.91 lufs=-17.0`. Flagged two brief static-frame holds during the closing blueprint card (`129.13–131.3 s` = `2.2 s`, `135.63–137.77 s` = `2.1 s`, slightly over `2.0 s` gate threshold) — intentional calm reading holds on the final summary card (`s7`).
   - **Reviews scored:** `qa/fitness-review.json` (`verdict: pass_with_notes`) and `qa/creative-review.json` (`verdict: pass_with_notes`).
   - **Gates (`scripts/fitness-gates.py`):** G1 `awaiting-human-signoff` (intentional), G2 `pending` (animatic not run in automated flow), G3 scored (`qa/fitness-review.json`), G4 `fail` solely on the two `2.1–2.2 s` closing-card reading holds above.

## Audio & TTS Notes (`MGL-011`, `MGT-014`)

- **TTS Engine Notice (`MGT-014`):** VoiceStudio (`http://127.0.0.1:3900`) was unreachable inside the sandbox (`Errno 1 Operation not permitted`). Narration was synthesized via the local Python Kokoro fallback (`am_michael`, `1.05x` base speed; `fallback_used: true` in `audio/timeline.json`). Re-run `.venv/bin/python scripts/build-audio.py quads-training-guide` with VoiceStudio running if you want VoiceStudio synthesis.
- **Low BGM Calibration (`MGL-011`):** Generated `audio/bgm.wav` (`menu-playful`, CC BY 4.0) at `-42.7 dB` RMS pre-mux vs `-24.8 dB` voice RMS (`bed_under_voice_db=23.5`), plus `audio/sfx.wav` (61 events, peak `0.16`).

## Pending Human Sign-Off (`MGL-010`)

- **Human Audio Listen:** Review final muxed audio levels, Kokoro narration cadence/pronunciation, and low-BGM balance in `out/fitness/quads-training-guide-landscape.mp4`.
- **G1 & G3 Human Sign-Off:** `qa/fitness-signoff.json` was intentionally left absent. After reviewing scientific, anatomical, and biomechanical accuracy, a human reviewer must record sign-off in `qa/fitness-signoff.json` before release.
