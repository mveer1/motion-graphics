# Motion Lab: Business Vision

## Purpose

Motion Lab exists to produce our own content: narrated explainers, short-form social videos, and **Sinew** — a fitness brand built through motion graphic videos covering gym, running, and fitness.

## Sinew Brand

**Sinew** (*"See what your body is doing."*) is our dedicated fitness brand built on the Motion Lab pipeline (`specs/fitness-spec.json`, `docs/fitness-studio.md`):

- **Mission:** build a recognizable, evidence-first fitness brand using motion graphic videos related to **gym**, **running**, and **fitness**.
- **Content pillars:**
  - **Strength training for running:** running economy, single-leg strength, load management, and programming alongside mileage.
  - **Gym and bodybuilding:** hypertrophy, progressive overload, exercise selection, biomechanics, technique, and programming.
  - **Fitness, muscle growth, and performance:** exercise physiology, recovery, nutrition, aerobic and energy systems, and myth-busting.
- **Brand identity:** anchored by mascot **Tibi** (2D Cobalt Sculpt and 3D Three.js rigs), the `sinew-lab` style system, `body-lab` style template, and strict scientific, anatomical, and biomechanical accuracy gates.

## What we're optimizing for

- **Deliverables:** narrated explainers and short-form social videos (across Sinew fitness and broader Motion Lab topics), in exactly three types (`specs/video-types.json`), each with a 15 s margin at both ends:
  - **Short-form (micro explainer):** 20-60 s, portrait. Instagram Reels, YouTube Shorts. One idea, Hook, Explanation, Payoff.
  - **Mid-form (focused explainer):** 60-180 s, portrait or landscape. YouTube, Instagram, LinkedIn. One concept in depth, with a visual demonstration.
  - **Long-form (documentary or deep dive):** 5-12 minutes, landscape (portrait when the brief asks: first used for the upper-body workout film, 2026-11-09). Primarily YouTube. Narrative-driven, told in chapters.
  Each form has its own storytelling, scripting, pacing and editing playbook; subject knowledge (fitness, history, technology, science, finance, ...) is separate (`docs/video-forms.md`).
  Any of them can be part of a series, and a series may mix types.
- **Quality bar:** premium visual craft and clear, accurate explanation are equally important. Neither is traded away for the other.
- **Speed:** fast shipping is not a current priority.

## Subjects

All 9 categories in `specs/categories.json`: fitness and exercise science (**Sinew**: gym, running, and fitness), technology and software, business and finance, science and research, history, mathematics, news, mythology, and storytelling.

## Goals and scale

- **6-month goal:** ship a set number of finished videos. The exact count is not yet decided.
- **Expected cadence:** roughly weekly. This is not finalized.
- **Timeline:** no dated milestones yet.

## What "shipped" means

A video is shipped once it is rendered in the format of its type: portrait for a short-form film, portrait or landscape (as the brief chose) for a mid-form film, landscape (or portrait, when its brief asks) for a long-form film. Only that format is rendered.

## Constraints

- **Hardware:** both **8 GB** and **16 GB** Apple Silicon M2 machines are active workstations (`specs/host-profiles.json`). Compositions must stay portable within the 8 GB floor (<= 1.5 GB per-worker footprint, <= 1M polys in default Blender scenes), and the one-heavy-job-at-a-time lock (`session-guard.py`) remains permanent on both hosts.

## Non-goals

- No cloud rendering. Everything runs locally on Apple Silicon.
- No live-action footage. Motion graphics only.
- No in-house voice actors. Narration is synthetic (VoiceStudio with `Kokoro-82M` on 8 GB / `VoxCPM2-8bit` on 16 GB, with local Kokoro fallback; `specs/voice-presets.json`).
