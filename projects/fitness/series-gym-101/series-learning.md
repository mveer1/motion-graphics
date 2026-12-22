# Series Learning — Gym 101 (`projects/fitness/series-gym-101`)

> Consolidated `/media-critic` learnings across all **8 Gym 101** films (`video-critic`, `audio-critic`, `narration-critic`) paired with the owner's series-alignment directive (2026-12-20). Per `media-critic` synthesis rules, **domain scores are preserved separately and never averaged.**

---

## 1. Baseline Scorecard (Pre-Alignment Renders)

| Project | Current Format & Engine | Dur (s) | WPM (speech) | Voice / Spd | Video (/100) | Audio (/100) | Narration (/100) | Baseline Verdict |
|---|---|---:|---:|---|---:|---:|---:|---|
| `back-training-guide` | 1280×720 · 3D | 154.5 | 149.8 | `am_michael` 1.05 (kokoro fallback) | **53.0** (cf=1) | **59.5** *(partial, w=40)* | **68.6** | `fail_critical_issue` |
| `biceps-curls-rated` | **720×1280 · 2D** | 150.0 | 150.8 | `am_michael` 1.08 (voicestudio) | **40.2** (cf=2) | **52.9** *(partial, w=59, cf=1)* | **58.6** | `fail_critical_issue` |
| `calf-training-ranked` ⭐ | 1280×720 · 3D | 116.5 | **203.0** | **`am_liam` 1.1** (kokoro) | **65.0** (cf=0) | **60.4** *(partial, w=49)* | **63.4** | `needs_substantial_work` |
| `chest-training-guide` | 1280×720 · 3D | 166.9 | 131.0 | `am_michael` 1.05 (kokoro fallback) | **76.8** (cf=0) | **82.2** *(complete)* | **67.6** | `usable_with_revisions` |
| `hamstrings-training-guide` | 1280×720 · 3D | 154.3 | 165.0 | `am_michael` 1.05 (kokoro fallback) | **50.8** (cf=0) | **54.9** *(partial, w=35)* | **70.8** | `needs_substantial_work` |
| `quads-training-guide` | 1280×720 · 3D | 140.5 | 160.2 | `am_michael` 1.05 (kokoro fallback) | **50.2** (cf=1) | **59.5** *(partial, w=44)* | **64.6** | `fail_critical_issue` |
| `shoulder-training-guide` | 1280×720 · 3D | 166.5 | 139.7 | `am_michael` 1.05 (kokoro fallback) | **48.6** (cf=2) | **60.0** *(partial, w=35)* | **69.6** | `fail_critical_issue` |
| `triceps-training-ranked` | **1280×720 · 2D** | 168.0 | 154.4 | `am_michael` 1.05 (kokoro fallback) | **34.2** (cf=4) | **54.9** *(partial, w=35)* | **63.4** | `fail_critical_issue` |

*Coverage note:* Seven newly reviewed `audio-critic` reports are `partial` because `read_file` with `AudioOptions` returned generated ASR transcripts rather than live studio-monitor playback for timbre, prosody, and masking. Full human listening remains required before final public release.

---

## 2. Systemic Root Causes Found Across the Series

### A. Visual & 3D Execution (Shared Defects)
1. **Boxed cards, pills, outlines, fills & formal notations (8/8 videos):** Rounded white bordered cards, pill tags, progress strips, `EXERCISE 04 / 06` headers, and dark charcoal caption boxes made films look like PowerPoint slideshows. `calf-training-ranked`'s ghosted background numerals (e.g., `4` at `1:02`) proved far cleaner than explicit headers.
2. **2D instead of 3D corridor (2/8 videos — CRITICAL):** `biceps-curls-rated` (portrait 2D) and `triceps-training-ranked` (landscape 2D) lacked the 3D gym corridor and camera choreography—and both showed **wrong exercises** (`biceps`: 7/10 reused standing DB curl next to detached SVG props; `triceps`: bench press for skull crushers, overhead press for cable pushdown, push-up for kickback, Tibi cropped off-screen for 31.7s).
3. **Static slideshow holds & end-card freezes (6/8 videos):** `shoulder` (5 freezes >2s), `back` (3 freezes, 7.07s), `quads` (2 freezes), `triceps` (1), `hamstrings` (1) all used a near-opaque `endBg` (`0.94`) with tiny `8px` drift over 17–22s.
4. **Mis-anchored pins & wrong bone lookups (4/8 videos — CRITICAL):**
   - `quads`: `fig.world('pelvis')` does not exist in `tibi3d.js` (bone is `'hips'`), silently returning `(0,0,0)` and pinning text at the bottom-left frame edge.
   - `shoulder`: `"Front delt"` on sternum, `"Side delt"` on pec, `"Forearms vertical"`/`"Thumbs neutral"` on head crown, `"Sweep elbows wide"` on sports bra; `"Fix: stack ribs down"` still ran the arched rig.
   - `back`: `"Front overhand · medium width"` attached to the back of Tibi's head; side angle hid grip width.
   - `hamstrings`: Hip-anchored pins contradicted live looping poses.
5. **Wardrobe & shorts occluding target muscles (`back`, `hamstrings`, `quads`, `shoulder`):** Opaque black sports bra cut horizontally across female Tibi's back anatomy (`back` s2/s6, `shoulder` s6); opaque black shorts hid ~70% of hamstrings/glutes (`hamstrings` s2–s6) and rectus femoris hip origin (`quads` s2).
6. **Logo / caption / overlay collisions (6/8 videos):** `back` (logo overlaps `"exercise"` in disclaimer), `shoulder` (caption covers Sinew lockup), `triceps` (icon overlaps row `#6`, badges cover hand/head), `calf` (rank pills cover heads, `dumbbell` pill hits ponytail), `hamstrings` & `quads` (dark caption box buries shoes/ankles/front heel during form cues).
7. **Orphan `stage.blob()` shadows & neighbor bleed (5/8 videos):** Hiding distant rigs via `fg.setVisible(false)` left dark floor blobs on empty floor and let adjacent station silhouettes bleed at frame edges.
8. **3D kit / prop geometry defects:** `exercises3d.js` `barbell-bench-press` lockout reach (`0.3` units beyond reach, `chest` G3 fail); `calf` floating treadmill slab & clipping donkey dumbbell; `hamstrings` leg-curl hand-into-rail clipping; `shoulder` rear-delt bench protrusion; `biceps` floating chin-up bar.
9. **Tiny text & sub-AA contrast (7/8 videos):** `10.8–18px` labels/citations below `--fs-floor` (`22.3px`), low-contrast gold/emerald text on light paper (`2.65–3.24:1`), and fade-ghosted caption boxes.
10. **Monotonous left-column template (6/8 videos):** `s2–s6` (~73–76% of runtime) repeated identical text-left / lone-Tibi-right splits with zero variety in angle or shot scale.

### B. Audio Pipeline & Toolchain Bugs (Systemic — Fix Once in Shared Tooling!)
1. **`sinew_sound.py:183` `+6 dB` auto-makeup bug (ALL `sinew_sound.py` films):** `alimiter=limit=-6dB` omits `:level=disabled`. FFmpeg defaults to `level=true`, boosting BGM right back up by **+6.0 dB**! Confirmed empirically on `calf-training-ranked` (`menu-playful.wav`: `-38.19` → `-32.19 dB`). Fix: `:level=disabled` AND measure BGM loudness via true `ebur128` integrated LUFS (accounting for mono vs stereo!).
2. **`scripts/studio.py:1721` `amix` 24 kHz mono collapse & `normalize=1` outro surge (ALL 8 films):**
   - `narration-full.wav` (24 kHz mono) sits at `amix` input `0`, forcing 48 kHz stereo `bgm.wav` down to **24 kHz mono** (brickwall cutoff >12 kHz, stereo width lost, uncorrelated `L/R corr=0.031` folds hotter than `(L+R)/2` metering).
   - `amix` defaults to **`normalize=1`**, ramping BGM up **+3.5 to +6 dB** in the outro once narration finishes!
   - Single-pass `loudnorm` pumps outro music tails up another **+6 to +8 dB** (`back`: `+8.4 dB`, `quads`: `+14.6 dB` surge!).
   - **Fix:** Upmix/resample all `amix` inputs to **48 kHz stereo**, use `amix=inputs=N:duration=longest:dropout_transition=2:normalize=0`, and run **two-pass linear `loudnorm=I=-16:TP=-1.5:LRA=11:linear=true`**.
3. **BGM level & `calf-training-ranked` baseline:**
   - `calf-training-ranked` delivered post-mux BGM **~7.8 LU below narration** (pre-`loudnorm` isolated `amix`: `-42.1 LUFS` BGM vs `-34.3 LUFS` narration; `+3.93 dB` SNR in `1–3.4 kHz` speech band — far too loud).
   - Owner ruling (2026-12-20): **"50% lower than what is there in the calf training video"** (`-6 dB`, i.e. at least `13.8 LU` below narration). The first alignment pass targeted `16–18 LU`; the ongoing rule is now absolute, **`24–28 LU` below speech** (`MGL-011`, Section 6).
4. **`biceps-curls-rated` 6s BGM dead-air hole (115–121s):** `guitar-synth-beat.wav` fades out internally before looping. Standardizing the series on a clean, verified loop (`menu-playful` with crossfaded seamless gain-matched trim, zero loop dips) fixes this!
5. **Inconsistent narration speed & voice (8/8 videos):** `calf-training-ranked` runs **`am_liam` at `speed=1.1` (`203.0 WPM`)**, while all 7 others run `am_michael` at `1.05–1.08` (`131–165 WPM`). Owner ruling: **match `calf-training-ranked` fast-paced narration speed (`am_liam`, `speed=1.1` — ~190–205 WPM!) across the entire series!**
6. **Stacked Kokoro inter-scene gaps (8/8 videos):** Baked clip head/tail silence (~0.38s + ~0.58s) stacks onto `pause.wav` (`0.45–0.55s`), producing `1.2–1.6s` dead pauses. Fix: trim leading/trailing clip silence (keeping 40ms/80ms natural pads) or shrink `pause_sec` to `0.18–0.22s` so actual scene gaps land at a crisp `0.40–0.55s` matching fast `calf-training-ranked` energy!
7. **Broken `generate_bed_and_sfx.py` `ROOT` path (`HERE.parents[3]` vs `HERE.parents[4]`):** Projects nested under `projects/fitness/series-gym-101/<slug>/audio/` need `HERE.parents[4]`.
8. **Missing `audio/words.json` (`back`, `quads`, `shoulder`):** Forces approximate character-proportional captions instead of true word-timed highlighting! Generate real word timestamps for **all 8** films!
9. **TTS-hostile tokens (`biceps` CRITICAL):** `"1-to-5"` spoke as `"one to negative five"`, `"EZ-bar"` spoke as `"Es-Bar"`, `"incline/preacher"` spoke `"slash"`. Always supply clean spoken `tts_text` (`"one to five"`, `"E-Z bar"`, `"incline and preacher"`)!

### C. Narration & Scientific Integrity (Across All 8 Scripts)
1. **Unexplained jargon & rating scales:** `electromyography`, `serratus anterior`, `near failure`, `weekly hard sets`, `strength-maxing` / `1-5 scale` (never clarifying Sinew's editorial judgement vs lab data).
2. **Acute EMG vs hypertrophy conflation & study-scope precision:** Distinguish acute sEMG (`back` s4, `shoulder` s3/s6, `chest` s3, `quads` s5) from multi-week hypertrophy RCTs (`hamstrings` s6, `quads` s6, `calf` s3/s9, `triceps` s3/s6). Don't merge pairwise findings (`back` s3) or separate RCTs (`quads` s6) into one sentence.
3. **Specific script accuracy fixes:**
   - `biceps`: Promise 10 setups → only 9 scored aloud (Station 5 Preacher skipped!); `"1-to-5"` / `"EZ-bar"` / `"incline/preacher"` `tts_text`!
   - `calf`: Name measured muscle region (`lateral gastroc +12.4%`), clarify `near failure`, explain 1–5 editorial scale, unpack `s9`!
   - `hamstrings`: Fix `"four hamstring muscles"` → `"three hamstring muscles"` (four heads total: biceps femoris has two heads!); qualify RDL vs curl (`do_not_claim`).
   - `quads`: Split spliced RCT sentence in `s6`; tie `s4`/`s5` back to rectus femoris thesis; soften `"far less spinal load"`.
   - `triceps`: Clarify `"half your growth"` vs Maeo 2023 long-head (+28.5% vs +19.6%) & whole-triceps numbers; clarify weekly set options are pick-and-choose; explain 1–5 rubric.
   - `back`: Avoid claiming one-arm row `"spares"` lower back unconditionally; clarify EMG vs growth; gloss `EMG`/`hard sets`.
   - `chest`: Gloss `near failure`, `split sets`, `scaled push-ups`, `hard sets`; split `s10` 3-meta-analysis packing; tighten `s3`/`s8` study scoping.
   - `shoulder`: Gloss `EMG`, `serratus anterior`, `hard sets`; distinguish standing vs seated EMG nuance; qualify reverse-fly machine vs DB; don't label systematic review as meta-analysis.

---

## 3. Owner Series-Alignment Directive (2026-12-20) — Original Spec

> **Superseded in part — current values:** BGM `24–28 LU` below speech (`MGL-011`, Section 6); voice VoiceStudio `voxcpm2` `demo0001` (Section 7); mux = `studio.py build` constant-gain levelling (`AGENTS.md` section 7). **Pace:** the "fast, uniform `1.1`/`1.15`" ruling below is superseded by `MGL-003` (owner decision 2026-12-22): the next re-render of each film varies speed by scene job (slower on first explanations, mistakes and key numbers; faster only on recaps) instead of one speed throughout. Kept below as the record of the 2026-12-20 directive.

Every one of the **8 videos** in `series-gym-101` must converge on this exact unified standard:

| Axis | Standard for All 8 Gym 101 Videos |
|---|---|
| **Format & Length** | **Landscape `1280×720` @ 30 fps** (YouTube mid-form, **60–180 s**; convert `biceps-curls-rated` from portrait!) |
| **Background & Palette** | **Dark background** (`#0D111A` deep obsidian canvas, `#131926` dark wall/floor pads, subtle grid `rgba(148,175,240,0.10)`, rim lighting). Cobalt Tibi (`#2F56E0` / `#4A74F5`) pops vibrantly; coral muscle (`#FF5D47`), emerald evidence (`#1FD18D`), marigold spark (`#FFB224`). |
| **3D Look & Camera** | **All 8 videos use `T3.stage` 3D corridor** (converting `biceps` & `triceps` from 2D!). Continuous camera choreography at **start (hook move)**, **transitions (smooth dolly/glide/whip-pan + speed streaks)**, and **end (wide pullback + slow gentle orbit — zero freezes >2s!)**. `calf-training-ranked` is the 3D corridor & camera benchmark. |
| **Overlay Text (GLOBAL RULE)** | **Zero boxes, zero outlines, zero fills — text only!** No bordered cards, no rounded pills, no chip borders, no progress strips. **No formal notations** (`EXERCISE 03/04`, `01 / 04`, `UPGRADE 1 · TIP`), no slide titles, no tags. **Minimal text only**, plus **clever ghosted background numerals** on the 3D wall behind each station (like the huge `"4"` at `1:02` in `calf-training-ranked`!). Soft typographic contrast/hierarchy replaces boxes. |
| **Captions (GLOBAL RULE)** | Burned-in word-timed captions (`Studio.comp.captions` + `audio/words.json`). **No boxes, no outline, no fill — pure text only.** Spoken word highlighted in **complementary color to the accent** (`#2F56E0` cobalt → **`#FFB224` marigold amber**; crisp `#F4F6FB` inactive text). Default **bottom** lane (empty dark space), or upper/open space if lower third holds key feet/equipment! |
| **Audio — BGM** | Verified instrumental `menu-playful` (Sunsai, CC BY 4.0) or clean seamless mood bed, fixed `sinew_sound.py` (`level=disabled`), fixed `studio.py` (`48 kHz stereo`, `amix normalize=0`, **2-pass linear `loudnorm`**). **50% lower than `calf-training-ranked`** (`-6 dB` min below calf's `-7.8 LU` = `≤ -13.8 LU`; target **`-16 LU` to `-18 LU` below narration post-mux**, strictly quieter than calf and clear of speech masking!). |
| **Audio — Narration** | **Fast-paced matching `calf-training-ranked`:** **`am_liam` at `speed=1.1`** (~190–205 WPM), trimmed clip silences so inter-scene pauses stay crisp (`~0.40–0.50 s`), zero TTS-hostile tokens (`"1-to-5"` → `"one to five"`). |
| **Anatomy & Pin Integrity** | Use valid bone/skin rig anchors only (`hips`, never `pelvis`!). Keep anatomy views unobscured (use shirtless/ghosted/minimal-occlusion muscle highlighting so posterior thighs/back/rectus femoris stay visible!). Never show the wrong exercise! |

---

## 4. Per-Video Action Plan

1. **`calf-training-ranked`** *(3D landscape, 116.5s — reference)*: Dark obsidian 3D corridor, strip ALL boxes/cards/pills/formal `EXERCISE 0X/06` headers/borders/fills, keep giant ghosted numerals `1–6`, borderless captions with `#FFB224` spoken highlight, fix orphan blobs + treadmill base + donkey DB clip + end-card density, rebuild BGM at `-16..-18 LU` below speech (≥50% lower than baseline), keep `am_liam` `1.1` fast pace, add real end-camera orbit & crisp minimal ending!
2. **`chest-training-guide`** *(3D landscape, 166.9s)*: Fix upstream `barbell-bench-press` reach (or local clearance), convert to dark obsidian 3D corridor + ghosted numerals, strip all boxes/pills/formal headers & dark caption pill → borderless `#FFB224`-highlighted captions, re-synthesize `am_liam` `1.1` (~125–145s faster pace!) + clean `words.json` + low BGM (`-16..-18 LU`).
3. **`back-training-guide`** *(3D landscape, 154.5s)*: Convert to dark 3D corridor + ghosted numerals, fix `hook1`/`hook2` collision, fix female sports-bra back occlusion (use consistent male/unoccluded back view!), fix head-anchored pin, fix logo/disclaimer overlap, eliminate `s7` 3 freezes with live wide orbit, strip all boxes/pills/`01 / 04` headers, borderless captions + `words.json`, re-synthesize `am_liam` `1.1` (~115–125s!) + low BGM.
4. **`hamstrings-training-guide`** *(3D landscape, 154.3s)*: Convert to dark 3D corridor + ghosted numerals, make posterior thigh/glute highlight visible over/through shorts (anatomy cutout glow / bare-muscle mesh overlay!), fix hip-anchored pin contradictions, fix leg-curl hand clipping, eliminate `s7` freeze, vary camera moves, strip all boxes/pills/formal headers, borderless captions + `words.json`, fix `"four hamstring muscles"` → `"three hamstring muscles (four heads)"`, re-synthesize `am_liam` `1.1` (~120–130s!) + low BGM.
5. **`quads-training-guide`** *(3D landscape, 140.5s)*: Convert to dark 3D corridor + ghosted numerals, fix `fig.world('pelvis')` → `'hips'` bug (CF-01!), differentiate rectus femoris vs vasti visually, fix `s3`/`s5` pin anchors & right overflow, eliminate `s7` 2 freezes, keep front heel clear of captions, strip all boxes/pills/formal headers, borderless captions + `words.json`, re-synthesize `am_liam` `1.1` (~110–120s!) + low BGM.
6. **`shoulder-training-guide`** *(3D landscape, 166.5s)*: Convert to dark 3D corridor + ghosted numerals, fix all 5 wrong-landmark pins (`Front delt`/`Side delt`/`Forearms vertical`/`Thumbs neutral`/`Sweep elbows wide`), fix `s4` arch-fix scene so Tibi actually stacks ribs down cleanly, fix rear-delt bench protrusion, eliminate all 5 `s7` freezes, fix caption/logo overlap, strip all boxes/pills/formal headers, borderless captions + `words.json`, re-synthesize `am_liam` `1.1` (~120–135s!) + low BGM.
7. **`biceps-curls-rated`** *(2D portrait → **REBUILD to 3D landscape!**)*: Full rebuild in 3D obsidian corridor (`1280×720`) with authentic **unique 3D curl poses** (standing DB, EZ-bar/barbell, hammer, incline DB, preacher, Bayesian cable, standing cable, spider, concentration, supinated chin-up!), ghosted wall numerals `1–10` / key ranked stations, smooth start/transition/end camera moves, remove `"Re-hook:"` leak, fix `"1-to-5"` → `"one to five"`, `"EZ-bar"` → `"E-Z bar"`, `"incline/preacher"` → `"incline and preacher"`, replace looping BGM hole, borderless captions + `words.json`, re-synthesize `am_liam` `1.1` (~110–125s!) + low BGM.
8. **`triceps-training-ranked`** *(2D landscape → **REBUILD to 3D landscape!**)*: Full rebuild in 3D obsidian corridor (`1280×720`) with authentic **unique 3D triceps poses** (overhead DB/cable extension, lying skull crusher, parallel-bar dips, cable pushdown, close-grip bench press, DB kickback — ZERO wrong exercises!), ghosted wall numerals `1–6`, smooth start/transition/end camera moves, keep Tibi fully in frame (zero right-edge crop!), strip all boxes/pills/progress strips, borderless captions + `words.json`, fix logo/row overlap, re-synthesize `am_liam` `1.1` (~125–140s!) + low BGM.

---

## 5. Post-Alignment Render Verification (2026-12-20)

All **8 films** have been aligned, re-synthesized, rebuilt in the dark obsidian 3D corridor (`#0C1019`, `1280×720 @ 30 fps`), rendered sequentially under `heavy_lock`, muxed with **48 kHz stereo + `amix normalize=0` + pure constant linear gain + `alimiter(limit=-1.6dB, level=disabled)`** (eliminating both dynamic `loudnorm` pumping and `alimiter` `+6 dB` auto-makeup), poster-generated (`poster.jpg`), and visually inspected across 16-tile final contact sheets.

| Project | Final File | Format | Dur (s) | WPM | Size (MB) | Audio / Loudness | BGM Under Voice | Outro Tail | Black Gaps | Freezes ≥2s |
|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|
| `back-training-guide` | `renders/landscape/final.mp4` | h264 1280×720 @ 30 | 112.0 | 207.8 | 30.0 | aac 48 kHz 2ch · `-16.0 LUFS` / `-1.5 dBTP` | `18.4 LU` | `-41.6 LUFS` | 0 | 0 |
| `biceps-curls-rated` | `renders/landscape/final.mp4` | h264 1280×720 @ 30 | 121.5 | 189.7 | 21.9 | aac 48 kHz 2ch · `-16.0 LUFS` / `-1.6 dBTP` | `18.4 LU` | `-38.4 LUFS` | 0 | 0 |
| `calf-training-ranked` | `renders/landscape/final.mp4` | h264 1280×720 @ 30 | 107.0 | 216.5 | 22.6 | aac 48 kHz 2ch · `-16.1 LUFS` / `-1.5 dBTP` | `18.4 LU` | `-35.0 LUFS` | 0 | 0 |
| `chest-training-guide` | `renders/landscape/final.mp4` | h264 1280×720 @ 30 | 117.5 | 187.4 | 23.3 | aac 48 kHz 2ch · `-16.1 LUFS` / `-1.5 dBTP` | `18.4 LU` | `-37.6 LUFS` | 0 | 0 |
| `hamstrings-training-guide` | `renders/landscape/final.mp4` | h264 1280×720 @ 30 | 112.0 | 228.6 | 25.7 | aac 48 kHz 2ch · `-16.0 LUFS` / `-1.5 dBTP` | `18.5 LU` | `-39.6 LUFS` | 0 | 0 |
| `quads-training-guide` | `renders/landscape/final.mp4` | h264 1280×720 @ 30 | 102.5 | 223.3 | 24.1 | aac 48 kHz 2ch · `-16.0 LUFS` / `-1.5 dBTP` | `18.3 LU` | `-35.4 LUFS` | 0 | 0 |
| `shoulder-training-guide` | `renders/landscape/final.mp4` | h264 1280×720 @ 30 | 121.0 | 193.2 | 24.0 | aac 48 kHz 2ch · `-16.1 LUFS` / `-1.5 dBTP` | `18.4 LU` | `-34.9 LUFS` | 0 | 0 |
| `triceps-training-ranked` | `renders/landscape/final.mp4` | h264 1280×720 @ 30 | 121.5 | 213.1 | 18.0 | aac 48 kHz 2ch · `-16.1 LUFS` / `-1.5 dBTP` | `18.4 LU` | `-37.4 LUFS` | 0 | 0 |

### Verified Fixes & Global Updates
- **Audio & voice alignment:** Local Kokoro `0.9.4` fallback used (`VoiceStudio` at `127.0.0.1:3900` was unreachable; `am_liam` at `speed=1.1` matches `calf-training-ranked`). Post-mux BGM sits **`18.3–18.5 LU` below narration** (~**10.6 dB / ~70% lower amplitude** than baseline `calf-training-ranked`'s `7.8 LU`, exceeding the 50% / `-6 dB` directive). Pure constant linear gain + `alimiter(level=disabled)` replaced dynamic `loudnorm` after `calf`'s first test pass triggered dynamic outro boosting (`-23.8` → `-35.0 LUFS`).
- **Global rule & runtime updates:** `specs/caption-presets.json` (`bare-text` default for `sinew-lab`), `src/studio/studio-base.css`, `src/studio/styles/sinew-lab.css` (`data-theme="dark"`), `src/studio/kits/fitness/tibi3d.js`, `src/studio/kits/fitness/film3d.js` (`bare: true`), `src/studio/kits/fitness/exercises3d.js` (`X3.raise.build` honors `o.x`/`o.z`), `.claude/skills/fitness/scripts/sinew_sound.py` (`level=disabled`, `qsin` crossfade, LUFS metering), `scripts/studio.py` (`48 kHz` stereo + `amix normalize=0`), `docs/motion-graphics-principles.md` (`MGL-011`, `MGL-012`), `docs/caption-design.md`.
- **Contact-sheet QA catches fixed & re-rendered:**
  - `calf-training-ranked`: added `s9` camera drift (eliminated `2.13s` freeze).
  - `back-training-guide`, `quads-training-guide`, `hamstrings-training-guide`: moved `"General education, not medical advice"` from `y=498` to `y=168` in empty obsidian sky and nudged opening/close cameras for shoe-to-caption clearance.
  - `shoulder-training-guide`: nudged `s1` opening camera for shoe clearance; confirmed Lateral Raise renders at emerald `3` (`X3.raise.build` fix).
  - `chest-training-guide`: switched 116 inherited `"lane": "upper"` caption cues (`9` scenes in `storyboard.json`) to `"lower"` (eliminating `t=109.1s` headline collision) and raised `s6–s7` fly-bench camera framing.
  - `triceps-training-ranked` & `biceps-curls-rated`: rebuilt fully in 3D obsidian corridor (`6` and `10` unique exercise stations respectively) and added continuous camera orbits (`triceps` `s8–s9`; `biceps` `s8`, `s11`, `s13`) to reach `0` freezes ≥2s.
- **Superseded renders:** Archived under each project's `renders/history/pre-gym101-align/` (including `biceps-curls-rated`'s old `portrait/` render).

### Remaining Human / Upstream Follow-Ups
- **Human audio listening (`final_mix_listened`):** Perceptual studio-monitor listening across the 8 newly rendered finals for voice timbre, prosody, and masking remains a human gate before public upload.
- **Fitness accuracy & sign-off (`qa/fitness-signoff.json`):** No automated run approves scientific/anatomical accuracy (`MGL-010`). Human reviewer sign-off remains open, including confirming `biceps-curls-rated`'s rebuilt stations and checking minor `s6` rear-view anatomy/wardrobe preferences.
- **Upstream `barbell-bench-press` reach in `src/studio/kits/fitness/exercises3d.js`:** Rebuilt `chest-training-guide` uses kit `press` (dumbbell press) cleanly, leaving the upstream `barbell-bench-press` reach offset (`0.3` units) unpatched for future films that select it.
- **Out-of-scope `_studio` drift:** `scripts/workspace-governance.py` exited `0` with expected drift warnings on non-Gym-101 projects whose vendored `src/_studio/` predates the canonical `src/studio/` changes; run `python scripts/studio.py upgrade --all` separately only when ready to archive superseded renders in other projects.
- **Legacy `audio/generate_bed_and_sfx.py`:** Older per-project scripts still reference `HERE.parents[3]` instead of `HERE.parents[4]`; alignment used `sinew_sound.py` directly.

---

## 6. V2 Owner-Feedback Pass (2026-12-21)

Addressed the owner's post-watch feedback across all **8 films** and recorded the ongoing global rules in `docs/motion-graphics-principles.md` (`MGL-011`, `MGL-013`) and `.claude/skills/fitness/scripts/sinew_sound.py`.

1. **Global understated BGM (`MGL-011`):** Lowered `sinew_sound.py` default `bed_under_voice_db` from `18.0` to **`22.0`** (`+4.4 dB` mux gain → **`26.4–26.5 LU` below speech post-mux**, `-42.4 LUFS` in `-16 LUFS` master; `8.0 dB` / ~60% quieter than the prior `18.4 LU` mix). Ongoing global rule written as an absolute target (`24–28 LU` below speech post-mux), never a relative `"50%"` instruction.
2. **Beginner-friendly, personal narration & overlays (`MGL-013`):** Rewrote all 8 `src/narration.json` scripts into warm, conversational `"you"` coaching with **0 banned clinical/medical muscle terms** (`gastrocnemius`, `soleus`, `rectus femoris`, `vasti`, `biarticular`, `pectoralis major`, `serratus anterior`, `rhomboids`, `trapezius`, `brachialis`, `brachioradialis`, `supinated`, `electromyography`, `EMG`, `lumbar`, `hypertrophy`, `MRI`, `RCT`, etc.), matched on-screen labels/pins to the same everyday wording, re-synthesized all 8 via local Kokoro `0.9.4` (`am_liam @ 1.1` — VoiceStudio `127.0.0.1:3900` unreachable), and re-aligned Whisper `small.en` word-timed phrase captions + `cues.js` + `data-duration`.
3. **3D equipment-to-figure placement fixes (verified via Playwright & final contact sheets):**
   - `biceps-curls-rated`: Preacher curl pad re-angled under upper arms (`y=286, z=108, rot=0.88`), Spider curl torso moved onto pad (`z=Z[7]+22`, feet flat), Standing cable spacing & handle bar (`Z[6]+290`), Concentration curl `1.15×` DB & tucked elbow (`plR: 72`), Chin-up replaced with rig3d-solved `T3.scene(stage, 'pull-up', ...)` (hands locked on bar).
   - `triceps-training-ranked`: Skull crusher & close-grip bench fixed from rigid diagonal plank to back flat on bench (`y=232, z=Z[k]+135`) with 90° knees & flat floor feet (`fz=Z[k]+295`); Parallel dips rails aligned to palm height (`x=±100, y=390`); Cable pushdown tower pulled closer (`Z[3]+205`, wheel `Z[3]+97`) for vertical cable to gold-capped bar; DB kickback torso/upper-arm hinge (`pitch: 65, sh: -25`, `1.0×` DB); continuous camera orbits added on `s3`/`s6`/`s8`/`s9` + wider `s2` overhead framing.
   - `shoulder-training-guide`: Rear-delt fly chest pad shortened/raised (`len=225, y=342, z=118`) and angled side-3/4 (`az=112..138`).
   - `back-training-guide`, `quads-training-guide`, `hamstrings-training-guide`, `calf-training-ranked`: Cleaner side/3/4 angles on pulldown (`az=118..148`), one-arm row (`az=248..274`), leg press (`az=88..102`), seated leg curl (`az=88..104`), and brightened treadmill frame + side handrail arms + console screen; added continuous `s2` camera drifts in `calf-training-ranked`.

| Project | Final MP4 | Dur (s) | WPM | Size (MB) | Loudness / TP | BGM Under Voice | Outro Tail | Blacks / Freezes |
|---|---|---:|---:|---:|---|---:|---:|---|
| `back-training-guide` | `renders/landscape/final.mp4` | 107.0 | 242.0 | 28.2 | `-16.0 LUFS` / `-1.6 dBTP` | `26.4 LU` | `-43.4 LUFS` | 0 / 0 |
| `biceps-curls-rated` | `renders/landscape/final.mp4` | 111.5 | 206.9 | 21.3 | `-16.1 LUFS` / `-1.5 dBTP` | `26.5 LU` | `-49.9 LUFS` | 0 / 0 |
| `calf-training-ranked` | `renders/landscape/final.mp4` | 118.5 | 231.1 | 25.9 | `-16.0 LUFS` / `-1.5 dBTP` | `26.5 LU` | `-37.8 LUFS` | 0 / 0 |
| `chest-training-guide` | `renders/landscape/final.mp4` | 142.5 | 217.3 | 27.3 | `-16.1 LUFS` / `-1.5 dBTP` | `26.5 LU` | `-41.7 LUFS` | 0 / 0 |
| `hamstrings-training-guide` | `renders/landscape/final.mp4` | 107.5 | 255.7 | 24.7 | `-16.1 LUFS` / `-1.5 dBTP` | `26.5 LU` | `-41.8 LUFS` | 0 / 0 |
| `quads-training-guide` | `renders/landscape/final.mp4` | 103.0 | 242.9 | 23.9 | `-16.1 LUFS` / `-1.5 dBTP` | `26.4 LU` | `-44.0 LUFS` | 0 / 0 |
| `shoulder-training-guide` | `renders/landscape/final.mp4` | 112.5 | 224.5 | 22.0 | `-16.1 LUFS` / `-1.6 dBTP` | `26.5 LU` | `-37.4 LUFS` | 0 / 0 |
| `triceps-training-ranked` | `renders/landscape/final.mp4` | 124.5 | 223.2 | 20.3 | `-16.0 LUFS` / `-1.5 dBTP` | `26.4 LU` | `-42.9 LUFS` | 0 / 0 |

*(Note: Live human listening for voice timbre/prosody/masking and human fitness accuracy sign-off `qa/fitness-signoff.json` remain open before public upload.)*

---

## 7. V3 VoiceStudio (`voxcpm2`) Full Redo (2026-12-21)

Started the local VoiceStudio backend (`voicestudio voices list`, `v0.6.1`, MPS accelerated), pinned `mlx-audio` / **`voxcpm2`** (`mlx-community/VoxCPM2-8bit`, `apache-2.0`, `apple-silicon-16gb` default), set `pause-fill=silence`, and re-synthesized **all 8** beginner-friendly Gym 101 scripts using `profile_id="demo0001"`, `effect_preset="podcast"`, `voice_preset="fitness"`, `speed=1.15`, `seed=42`, and **`--no-fallback`** (`fallback_used: false` verified on every `timeline.json`). Re-aligned Whisper `small.en` word-timed bare-text phrase captions (`upper: 0`), rebuilt `audio/bgm.wav` at `bed_under_voice_db=22.0` (`26.3–26.5 LU` below speech post-mux, `MGL-011`), bumped exercise rep loops (`reps: 55` in `chest`, `biceps`, `triceps`, `shoulder`), flushed VoiceStudio VRAM (`vram_after: 0.0`) and stopped the idle server (`voicestudio stop`), re-rendered all 8 sequentially under `heavy_lock`, muxed with pure constant linear gain (`-16.0 LUFS`, `TP=-3.2..-4.1 dBTP` — zero limiting!), regenerated posters, and verified all 8 final 16-tile contact sheets.

| Project | Final MP4 | Dur (s) | WPM | Size (MB) | Loudness / TP / LRA | BGM Under Voice | Outro Tail | Blacks / Freezes | Provenance |
|---|---|---:|---:|---:|---|---:|---:|---|---|
| `back-training-guide` | `renders/landscape/final.mp4` | 120.5 | 213.3 | 30.6 | `-16.0` / `-3.5 dBTP` / `2.9 LU` | `26.3 LU` | `-44.3 LUFS` | 0 / 0 | `voicestudio:voxcpm2` (`fb=false`) |
| `biceps-curls-rated` | `renders/landscape/final.mp4` | 134.0 | 170.0 | 24.8 | `-16.0` / `-3.2 dBTP` / `3.9 LU` | `26.3 LU` | `-42.9 LUFS` | 0 / 0 | `voicestudio:voxcpm2` (`fb=false`) |
| `calf-training-ranked` | `renders/landscape/final.mp4` | 132.0 | 206.9 | 27.8 | `-16.0` / `-3.6 dBTP` / `3.2 LU` | `26.5 LU` | `-51.2 LUFS` | 0 / 0 | `voicestudio:voxcpm2` (`fb=false`) |
| `chest-training-guide` | `renders/landscape/final.mp4` | 152.0 | 203.6 | 28.6 | `-16.0` / `-3.5 dBTP` / `3.5 LU` | `26.4 LU` | `-49.7 LUFS` | 0 / 0 | `voicestudio:voxcpm2` (`fb=false`) |
| `hamstrings-training-guide` | `renders/landscape/final.mp4` | 117.5 | 233.1 | 26.3 | `-16.0` / `-3.4 dBTP` / `3.5 LU` | `26.3 LU` | `-45.0 LUFS` | 0 / 0 | `voicestudio:voxcpm2` (`fb=false`) |
| `quads-training-guide` | `renders/landscape/final.mp4` | 115.5 | 214.7 | 25.9 | `-16.0` / `-4.1 dBTP` / `2.1 LU` | `26.4 LU` | `-46.6 LUFS` | 0 / 0 | `voicestudio:voxcpm2` (`fb=false`) |
| `shoulder-training-guide` | `renders/landscape/final.mp4` | 126.0 | 199.7 | 23.9 | `-16.0` / `-3.5 dBTP` / `2.7 LU` | `26.3 LU` | `-44.8 LUFS` | 0 / 0 | `voicestudio:voxcpm2` (`fb=false`) |
| `triceps-training-ranked` | `renders/landscape/final.mp4` | 139.0 | 199.0 | 21.9 | `-16.0` / `-3.7 dBTP` / `3.3 LU` | `26.4 LU` | `-42.4 LUFS` | 0 / 0 | `voicestudio:voxcpm2` (`fb=false`) |

*(Note: `biceps-curls-rated` closing orbit easing changed from `sine.inOut` to continuous linear `'none'`, `dist: 12200 → 10200`, clearing the final `2.5s` ease-out freeze at `130.2–132.7s`. Perceptual speaker listening `final_mix_listened` and human fitness accuracy sign-off `qa/fitness-signoff.json` remain open before public upload.)*

---

## 8. Open Follow-Ups (2026-12-22)

1. **Pace (`MGL-003`):** all 8 V3 films run one speed (`1.15`) on every scene (measured `170–233 WPM`). Before the next re-render, set per-scene `speed` in `src/narration.json` by scene job (slower on first explanations, mistake/fix beats and key numbers; normal elsewhere; faster only on recaps), keeping speeds inside the story-writer range (`0.88–1.15`).
2. **Runtime & renders:** `studio.py upgrade --all` (2026-12-22) synced these projects to `1.20.1`. The V3 `final.mp4` files are not in this git worktree (renders stay on the Mac), so the next `studio.py build` on the render host re-renders; it now levels loudness with one measured constant gain (no dynamic `loudnorm`), matching the manual V3 mux.
3. **Config fix (done 2026-12-22):** `project.json` `audio.model_id` (not a schema field, so ignored) was renamed to `audio.model: "voxcpm2"`, matching every `audio/timeline.json`, so narration stays current on any host. `"voice": "am_michael"` is left as is: editing voice fields re-triggers TTS.
4. **Blocking `validate` error on all 8:** `storyboard.json` scene times still reflect the pre-V2 audio (e.g. `calf` 116.5 s vs 132.0 s measured). Re-time each scene's start/end from `audio/timeline.json` without touching signed-off `why`/beats/`caption_lane` (never `beatmap.py storyboard --force`, `MGT-005`) before the next build.




