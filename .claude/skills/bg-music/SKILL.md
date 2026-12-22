---
name: bg-music
description: Select, verify (zero vocals/words), trim, cut, crossfade-merge, and loudness-normalize background music (`audio/bgm.wav`) for any video based on theme, style, and exact measured duration. Use whenever a project needs a themed background music bed, needs BGM matched to video length, or needs vocals/spoken words screened out of candidate music tracks.
---

# Background Music (`bg-music`)

Selects and prepares a **100% instrumental**, length-matched, mix-ready background music bed at `projects/<slug>/audio/bgm.wav` for any studio or legacy video project.

---

## 1. Core Rules

1. **Zero Words / Zero Vocals (Hard Gate):** Never place music containing lyrics, singing, spoken-word samples, vocal chops, ad-libs, or producer tags under narration. Any candidate with detected speech or vocals must be rejected—or have only its verified instrumental segments cut and merged.
2. **Exact Length Match:** `audio/bgm.wav` must match the measured video/timeline duration (`target_dur`, derived from `storyboard.json`, `audio/words.json`, or `ffprobe` on `renders/visuals.mp4`), with clean fade-in (`0.5–1.5 s`) and fade-out (`1.5–3.0 s`).
3. **Standard Output Format:** Always write `projects/<slug>/audio/bgm.wav` as **48 kHz (or 44.1 kHz) stereo 16-bit PCM WAV (`pcm_s16le`)**. Both `studio.py build` and legacy `build-project.sh` / `render.sh` prioritize `audio/bgm.wav` over `.mp3` and do not auto-detect `.m4a`.
4. **Dim Bed Loudness (`MGL-011`):** In the final mix the bed sits **`24–28 LU` below the narration** (about `-40` to `-44 LUFS` in a `-16 LUFS` master). Level `bgm.wav` relative to the *measured* narration loudness, not to a fixed dBFS value, and account for the muxer's gain: `studio.py build` applies `volume=0.6` (`-4.4 dB`), so level the bed `22 dB` under the voice pre-mux (`bed_under_voice_db=22.0`, the `sinew_sound.py` default); legacy `build-project.sh` / `render.sh` apply `volume=0.25` (`-12 dB`), so level it about `14 dB` under the voice there.

---

## 2. Step 1 — Determine Theme & Target Duration

Read the project's metadata before browsing tracks:
- **Theme & Mood:** Check `brief.json` (`objective`, `categories`, `creative_directions`, `style`), `project.json` (`video_type`: `short`, `mid`, `long`), and `storyboard.json` (pacing, emotional arc).
- **Target Duration (`target_dur`):** Sum measured narration + pause durations (from `storyboard.json` / `build-audio.py` / `ffprobe`), or measure `renders/visuals.mp4` if visuals are already rendered.

### Theme Mapping (`assets/audio/bgm/`)

Start with the curated, pre-vetted library in `assets/audio/bgm/`:

| Theme Folder | Mood / Visual Fit | Typical Project Categories |
|---|---|---|
| `cinematic` | Orchestral, dramatic, sweeping, epic | Mythic tales, history, documentaries, high-stakes explainers |
| `electronic` | Synth pulse, modern, energetic, kinetic | Tech, AI, systems, finance/crises, fitness/action |
| `lofi-chill` | Warm e-piano, laid-back beat, modern | Coding, productivity, casual explainers, modern lifestyle |
| `playful` | Upbeat, bouncy, bright, quirky | Consumer promos, fun comparisons, light educational reels |
| `quiet` | Minimalist piano, airy pads, delicate | Math, science, deep essays, calm reflections |
| `warm-acoustic` | Acoustic guitar, organic keys, human | Recipes, craft, wellness, human stories |

If `assets/audio/bgm/` does not have a strong fit:
1. Check curated tracks in `assets/audio/` (e.g. `.m4a` / `.wav` files), **only** after passing the Zero-Words Gate (Section 3).
2. Source CC0 / CC BY instrumental tracks via `scripts/sfx-openverse.py "<query> instrumental" --limit 10 --download --out-dir assets/audio/bgm/<theme>`.

Inspect candidate durations and streams before selecting:

```bash
ffprobe -v error -show_entries format=duration,bit_rate -show_entries stream=codec_name,sample_rate,channels -of default=noprint_wrappers=1 "<candidate>"
```

Prefer candidates whose natural duration is `>= target_dur` or that loop cleanly without jarring key/tempo shifts.

---

## 3. Step 2 — Zero-Words / No-Vocals Verification Gate

Every candidate track—especially tracks sourced outside `assets/audio/bgm/`—must pass all three checks before entering a project:

1. **Metadata & Filename Check:** Reject tracks with vocal indicators (`vocal`, `feat.`, `lyrics`, `acapella`, `rap`, `spoken`, `remix w/ vocals`) unless you verify and isolate an instrumental-only section.
2. **Automated Speech / Lyric Detection (Whisper / Transcription Check):**
   Run Whisper (or the repo's speech transcription environment) on the candidate audio. If it outputs actual words or phrases (not empty output or generic `[Music]` tokens), **flag the timestamps** where speech/vocals appear:
   ```bash
   # Example using python Whisper / faster-whisper if available in .venv:
   .venv/bin/python -c "
   import sys
   # Transcribe candidate; reject or cut any segment with spoken/sung words
   "
   ```
   If Whisper is unavailable in the current environment, use `ffmpeg` spectral/mid-band inspection (`300 Hz – 3.4 kHz` vocal formant band) and explicitly note that automated transcription was not run.
3. **Action on Vocal Detections:**
   - **Vocals throughout:** Reject the track and pick another candidate.
   - **Vocals only in specific sections** (e.g., clean instrumental intro/outro, vocals in the middle): Cut out the vocal range completely (with at least `0.5 s` margin on both sides) and merge only the verified instrumental segments (Section 4).

---

## 4. Step 3 — Trim, Cut, and Merge to Match `target_dur`

Always decode and process to `48000 Hz`, stereo, `pcm_s16le` `.wav`.

### Case A: Track is Longer Than `target_dur` (Trim + Fades)

Pick a strong musical starting offset `START` (skipping dead air or overly sparse intros if needed), trim to `TARGET_DUR`, and apply smooth fades:

```bash
ffmpeg -y -hide_banner -loglevel warning \
  -ss <START> -t <TARGET_DUR> -i "<input>" \
  -af "afade=t=in:st=0:d=1.0,afade=t=out:st=<TARGET_DUR - 2.0>:d=2.0" \
  -ar 48000 -ac 2 -c:a pcm_s16le \
  "projects/<slug>/audio/bgm.wav"
```

### Case B: Removing Unwanted Sections (Cut + Crossfade Merge)

To remove a middle section (e.g., a vocal drop, harsh transition, or silence from `CUT_START` to `CUT_END`) and join the clean parts seamlessly with `acrossfade`:

```bash
ffmpeg -y -hide_banner -loglevel warning \
  -i "<input>" \
  -filter_complex "\
[0:a]atrim=0:<CUT_START>,asetpts=PTS-STARTPTS[a0];\
[0:a]atrim=<CUT_END>:<END>,asetpts=PTS-STARTPTS[a1];\
[a0][a1]acrossfade=d=1.0:c1=tri:c2=tri,\
atrim=0:<TARGET_DUR>,\
afade=t=in:st=0:d=1.0,\
afade=t=out:st=<TARGET_DUR - 2.0>:d=2.0[out]" \
  -map "[out]" -ar 48000 -ac 2 -c:a pcm_s16le \
  "projects/<slug>/audio/bgm.wav"
```

### Case C: Track is Shorter Than `target_dur` (Loop + Crossfade Merge)

Never hard-concatenate (`concat`) a loop—always crossfade the seam so there is no click or abrupt bar cut:

```bash
# Example: 2 copies crossfaded by 1.5 s, trimmed to TARGET_DUR
ffmpeg -y -hide_banner -loglevel warning \
  -i "<input>" -i "<input>" \
  -filter_complex "\
[0:a][1:a]acrossfade=d=1.5:c1=tri:c2=tri,\
atrim=0:<TARGET_DUR>,\
afade=t=in:st=0:d=1.0,\
afade=t=out:st=<TARGET_DUR - 2.0>:d=2.0[out]" \
  -map "[out]" -ar 48000 -ac 2 -c:a pcm_s16le \
  "projects/<slug>/audio/bgm.wav"
```

For longer videos (`mid` or `long` form) where 3+ loops are needed, chain `acrossfade` stages or alternate two complementary instrumental tracks at chapter boundaries.

---

## 5. Step 4 — Loudness Normalization & Verification

1. **Measure the prepared bed:**
   ```bash
   .venv/bin/earshot measure "projects/<slug>/audio/bgm.wav"
   ```
2. **Level the bed against the narration (Rule 4):** measure `audio/narration-full.wav` integrated loudness (`V`), then normalize the bed to `V - 22` LUFS for `studio.py build` (or `V - 14` LUFS for legacy `build-project.sh` / `render.sh`), true peak `-12 dBTP` max. Sinew films get this from `sinew_sound.py` (`bed_under_voice_db=22.0`). Manual example with `V = -20`:
   ```bash
   ffmpeg -y -hide_banner -loglevel warning \
     -i "projects/<slug>/audio/bgm.wav" \
     -af "loudnorm=I=-42:TP=-12:LRA=7" \
     -ar 48000 -ac 2 -c:a pcm_s16le \
     "projects/<slug>/audio/bgm.norm.wav" && \
   mv "projects/<slug>/audio/bgm.norm.wav" "projects/<slug>/audio/bgm.wav"
   ```
3. **Final Verification:**
   - Confirm exact duration matches `target_dur` via `ffprobe`.
   - Confirm zero clipping and target loudness via `.venv/bin/earshot measure`.
   - After final muxing, run `scripts/run-qa-gates.sh` to verify all 5 QA gates pass, and confirm the bed sits `24–28 LU` below speech in the actual mix (`MGT-006`).
