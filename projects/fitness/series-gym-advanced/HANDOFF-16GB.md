# 16 GB Mac Handoff — `series-gym-advanced` (`GA-01` – `GA-20`)

> **Completed on:** `apple-silicon-8gb` (2026-12-21)  
> **Ready for:** `apple-silicon-16gb` (VoiceStudio `voxcpm2`, Whisper `words.json`, BGM/SFX mix, renders, QA, human sign-off)  
> **Series standard:** `projects/fitness/series-gym-advanced/SERIES-INSTRUCTIONS.md` (`Studio.version` **`1.20.1`**, **`sharp-teal`** bare captions, cool alabaster-slate **`#F2F5F8`**, Electric Teal **`#00756D`**, `pinecone-ambient` CC0 BGM)

---

## 1. What Was Completed & Verified on 8 GB
- **Prompt 01 (Series Init & Restyle):**
  - Added shared **`sharp-teal`** bare caption preset (`specs/caption-presets.json` + `src/studio/studio-base.css`, `Inter 400`, `6.2u` portrait, `#3E4C5E` base, `#00756D` highlight, zero box/outline/fill/shadow).
  - Added `#root[data-series="gym-advanced"], #root[data-theme="light-cool"]` tokens in `src/studio/styles/sinew-lab.css` (`#F2F5F8` / `#E5EBF2` / `#CDD6E2` / `#111827` / `#3E4C5E` / `#00756D` / `#C2410C`), leaving warm `#F6F3EC` (`gym-exercises`) and dark `#0C1019` (`gym-101`) 100% untouched.
  - Bumped `Studio.version` to **`1.20.1`** in `src/studio/studio-core.js` and updated `catalogue/data/shared/studio-runtime.json`.
  - Updated `projects/fitness/series-gym-advanced/series.json` + `projects/fitness/module.json` and wrote `SERIES-INSTRUCTIONS.md`.
  - Preserved all **4 existing legacy project folders** (`hip-thrust-vs-squat`, `knees-past-toes`, `standing-vs-seated-calf`, `upper-body-workout`) untouched!
  - Passed `series validate`, `module validate`, `motion-catalogue.py validate`, `workspace-governance.py`, and `74/74` tests in `tests/test-short-form.py`.
- **Prompt 02 (`GA-01` – `GA-10` Deep Pre-Production):**
  - Verified all primary citations live via **Europe PMC REST API (`resultType=core`)** verbatim abstracts (caught retracted `Barbalho 2019` `PMID:30779716`, corrected `Schoenfeld 2016` `PMID:26605807`, updated `Pelland 2026` / `Remmert 2026` / `Wolf 2025` / `Singer 2024` peer-reviewed statuses, flagged non-PubMed-indexed `Wolf 2023 IJSC`).
  - Authored complete `project.json`, `brief.json`, `fitness.json`, `research.json`, `research.md`, `research/dossier.json`, `beatmap.json`, `storyboard.json`, `src/narration.json`, `qa/story-review.json` (`"verdict": "in-progress"`, 3 distinct hook directions per film, real SHA-256 `signed` hashes), plus provisional `src/cues.js`, `src/captions.js`, `src/index.html` (`studio.py formats` applied), and `audio/generate_bed_and_sfx.py` (`ROOT = HERE.parents[4]`, `pinecone-ambient`, `bed_under_voice_db=22.0`).
  - Verified all **14** 3D exercise rigs with `node scripts/rig3d-check.js` (exit `0`).
  - Synced `_studio/` (`1.20.1`, 43 files each) across all 10 new projects and registered them in `series.json` (`14` total members).
- **Prompts 03 & 04 (`GA-11` – `GA-20` Deep Pre-Production):** same deliverables as Prompt 02 for the next 10 films; `series.json` now has **24 members** (4 legacy + 20 new, all new ones `planned`).
- **2026-12-22:** `studio.py upgrade --all` brought every project (including `gym-101` and `gym-exercises`) to runtime `1.20.1`; `studio.py build` now levels the mix with one measured constant gain instead of a dynamic `loudnorm` (`MGL-011`). The executed one-off prompts (`prompt-01` to `prompt-04`) were removed; they remain in git history (commit `d462c6f`).

---

## 2. Strictly Deferred to 16 GB Host (NOT Run Here)
- VoiceStudio `mlx-audio/voxcpm2` narration (`profile_id="demo0001"`, `effect_preset="podcast"`, `--no-fallback`)
- Whisper `small.en` `audio/words.json` alignment & `studio.py captions <slug> --timing words`
- Running `audio/generate_bed_and_sfx.py` to generate `audio/bgm.wav` & `audio/sfx-track.wav`
- `frame-review.py` contact sheets, `motion-qa.py composition`, `studio.py build` MP4 renders
- `fitness-qa.py`, `fitness-gates.py`, `media-critic`, human listening, `qa/fitness-signoff.json`

---

## 3. Ready-to-Paste Prompt for 16 GB Mac Session

```text
You are on the 16 GB Apple Silicon Mac (`apple-silicon-16gb`). Resume `projects/fitness/series-gym-advanced/` for `GA-01` through `GA-20`:

1. Read first:
   - `projects/fitness/series-gym-advanced/SERIES-INSTRUCTIONS.md`
   - `projects/fitness/series-gym-advanced/RESEARCH-SUMMARY.md`
   - `projects/fitness/series-gym-advanced/HANDOFF-16GB.md`
   - `docs/motion-graphics-principles.md` (MGL-001..MGL-013) & `docs/motion-graphics-technical-reference.md`

2. Pre-synthesis owner gates (DO NOT skip or fabricate):
   - Confirm owner HITL-2 (hook) and HITL-3 (blueprint summary, MGL-009) on each `qa/story-review.json` (currently `verdict: "in-progress"`).
   - Confirm owner decision on the 4 legacy folders (`hip-thrust-vs-squat`, `knees-past-toes`, `standing-vs-seated-calf`, and `upper-body-workout` at 316.2 s).
   - Run Earshot check + human listen on `assets/audio/bgm/electronic/pinecone-ambient.wav` (`109.97 s`, CC0 1.0) confirming zero vocals/speech tags and clean `qsin` crossfade loop seam for 120–180 s films.
   - Start VoiceStudio (`voicestudio voices list`) and confirm `mlx-audio/voxcpm2` (`demo0001`, `podcast`, `--no-fallback`).

3. Execute sequentially (one heavy job at a time via `session-guard.py`, starting with GA-01 pilot before batching GA-02..GA-20):
   Slugs (GA-01 .. GA-20):
     volume-paradox-advanced, rir-reps-short-of-failure, cns-fatigue-myth,
     deload-vs-week-off, masked-strength-fitness-fatigue, lengthened-partials-vs-full-rom,
     stimulus-to-fatigue-ratio, junk-volume-explained, lifting-straps-vs-raw-grip,
     sixty-second-rest-intervals, intensity-techniques-time-trade, long-femurs-squat-lean,
     flat-shoes-vs-lifting-heels, belt-valsalva-mechanics, bench-press-sticking-points,
     paused-reps-elastic-recoil, specialization-blocks-budget, maintenance-volume-minimum,
     mini-cuts-vs-long-cuts, diet-breaks-reverse-dieting

   For each `<slug>`:
   a) Synthesize narration via VoiceStudio voxcpm2 (`--no-fallback`):
      python3.12 scripts/build-audio.py <slug> --provider voicestudio --model voxcpm2 --profile-id demo0001 --effect-preset podcast --no-fallback
      Verify `fallback_used: false` in `audio/timeline.json`.
   b) Align word-timed captions (`sharp-teal` bare preset):
      python3.12 scripts/studio.py captions <slug> --timing words
      Restore display spellings for acronyms/numbers if Whisper alters them (`MGT-003`).
   c) Re-derive scene timing (`beatmap.py storyboard <slug>` WITHOUT overwriting signed-off `why`/beats/`caption_lane` — `MGT-005`!), update `src/cues.js`, refine provisional `src/index.html` SVG data curves/gauges/scales to match EVERY scene's storyboard beats & exact word timestamps (keep ZERO boxes/pills/slide notations `MGL-012`, `'hips'` anchor only, continuous linear close orbit!).
   d) Snap `audio/generate_bed_and_sfx.py` events to real word times and run:
      .venv/bin/python projects/fitness/series-gym-advanced/<slug>/audio/generate_bed_and_sfx.py
      Confirm `pinecone-ambient` sits `24–28 LU` below speech post-mux (`MGL-011`) and ZERO transition whooshes.
   e) Pre-render gate:
      python3.12 scripts/studio.py validate <slug>
      python3.12 scripts/frame-review.py <slug> --fonts google   (inspect EVERY sheet by eye, MGL-007!)
      python3.12 scripts/motion-qa.py composition <slug>
   f) Render sequentially (`studio.py build` mixes at 48 kHz stereo with `normalize=0`, then applies one measured constant gain to `-16 LUFS` with a peak-only `alimiter`; `< /dev/null`):
      python3.12 scripts/studio.py build <slug>
   g) Review:
      python3.12 scripts/fitness-qa.py projects/fitness/series-gym-advanced/<slug>/renders/portrait/final.mp4 --expect-audio
      python3.12 scripts/fitness-gates.py <slug>
      Run `media-critic` (video + audio + narration) and verify zero freezes >= 2 s, zero black gaps, crisp AA teal contrast on #F2F5F8, and light minimal gym prop density.
   h) Stop for human listening (`final_mix_listened`) and named human scientific/anatomical sign-off (`qa/fitness-signoff.json`, G1/G3). Never fabricate approval (`MGL-010`).
```

---

## 4. Open Owner Decisions Before Rendering
1. **`HITL-2` hook selection** and **`HITL-3` blueprint approval** for `GA-01`–`GA-20` (recommended option marked `"chosen": true` in each `qa/story-review.json`; it is a suggestion, not an owner choice).
2. **Legacy 4 folders:** restyle the 3 `short` films (`hip-thrust-vs-squat`, `knees-past-toes`, `standing-vs-seated-calf`) or leave grandfathered; archive or split `upper-body-workout` (`316.2 s`).
3. **`pinecone-ambient.wav` human listen** confirming analytical electronic feel & zero vocals.
4. **Light gym studio prop density sign-off** on `GA-01` pilot contact sheets before rendering `GA-02`–`GA-20`.
