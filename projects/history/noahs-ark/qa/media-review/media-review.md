# Media Review — Noah's Ark (`projects/history/noahs-ark`)

## 1. Verdict

**Overall:** needs substantial work  
**Release recommendation:** revise before release  
**Review status:** complete  
**Confidence:** medium  

`Noah's Ark` (`38.0 s`, `720x1280` portrait short for `instagram-reels`) delivers clean container encoding, crisp vocal articulation at target loudness (`-17.0 LUFS`), legible word-timed captions, explicit `Genesis` chapter citations, and a clear rising-water visual in `s4`, with zero confirmed P0 release blockers. However, the film needs substantial revision before release across both visual execution (`40.0/100`) and narration structure (`56.42/100`), alongside targeted audio pacing and stream fixes (`71.2/100`): systemic `immediateRender: false` bugs leave elements prematurely visible before blinking on cue across all six scenes and keep a white dove over the black raven during `s5`'s `"raven"` beat (`2.63 s`), while flat vector shapes miss the brief's `paper-cut` texture/shadows, CSS overrides turn white waves charcoal, Noah and a `135 m` scale reference are absent, five `1.34–1.44 s` digital-zero silences stall scene transitions, and scenes `s2–s6` compress underexplained facts without paying off `s1`'s opening promise. Overall confidence is `medium` because Genesis 6–9 primary-text fidelity (`N11`, `5%` weight) could not be assessed without a project research dossier.

## 2. Domain scorecard

| Domain | Score | Specialist status | Confidence | Main issue |
|---|---:|---|---|---|
| Visual | 40.0/100 (4.00/10) | complete | high | `immediateRender: false` blinks, dove over raven, freezes, missing paper-cut craft |
| Audio | 71.2/100 (7.12/10, 75% weight) | complete | high | Five `1.34–1.44 s` dead-air cut gaps, flat `1.15x` prosody, `36.10 s` AAC EOF |
| Narration | 56.42/100 (5.64/10, 95% weight) | complete | medium | Bare underexplained assertions (`s2–s6`), missing causal bridges and thesis payoff |

*Note: Music (`A7–A8`) and SFX (`A9`) are `not_applicable` (`25%` audio weight) because `project.json` disables music and SFX; primary-text source fidelity (`N11`, `5%` narration weight) is `not_assessed` because `brief.json` set `research.required: false`.*

## 3. What works

- **Crisp vocal intelligibility, accurate pronunciation, and target-compliant mix (`audio`: `A1`, `A2`, `A6`, `A10`, `0.0–36.025 s`):** Direct listening and measurements confirm all 102 words are cleanly articulated (`-21.6` to `-21.1 LUFS` across `s1–s6`), specialist terms (`Genesis`, `cubits`, `sacrifice`, `sevens`, `olive leaf`) are pronounced clearly, and the final mix hits `-17.0 LUFS` (within `-16 ± 2 LU`), `-1.4 dBTP`, and `0` clipped samples.
- **No-filler hook premise, unit conversion, and misconception reversal (`narration`: `N2`, `N6`, `N8`, `0.18–17.96 s`):** `s1` opens directly on cartoon familiarity in `3.2 s` without preamble, `s2` translates `300 cubits` into `"about a hundred and thirty-five metres"` with honest hedging, and `s3` crisply contrasts `"don't all come in twos"` with sacrificial `"sevens"`.
- **Translucent rising floodwater demonstration (`video`: `V1`, `21.7–24.4 s`):** In `s4`, the semi-transparent `#wat` water band climbs smoothly past both mountain peaks while keeping `ark4` floating on the wave crest, directly illustrating `"covers the mountains"`.
- **Readable word-timed captions and explicit verse headers on a warm palette (`video`: `V7`, `V8`, `V11`, `0.0–38.0 s`):** High-contrast `Nunito` `49.0–56.3 px` paper-label captions remain safely above the bottom Reels UI bar (`62.5%` / `75.2–75.4%` vs `76.6%` limit), paired with legible `Genesis` citations (`7:6 · 6:15`, `7:2`, `7:12 · 7:24`, `8:7–11`, `9:13`) on `#F7EFD8` cream.
- **Clean pre-resolution pause and CTA-free ending cadence (`narration`: `N12`, `audio`: `A4`, `34.46–38.0 s`):** The voice pauses deliberately (`34.46–34.78 s`) before `"never again."` and finishes at `35.43 s` without `"like and subscribe"` clutter.

## 4. Prioritized problems

### P1 — High impact

- **MC-001** | `cross_modal` (`synthesis_only`) | `major` | `0.18–38.0 s` (`s1–s6`)  
  **Observation:** Under a brief requiring `"Readable with sound off"` and `"no religious knowledge assumed"`, verbal omissions and uninformative or missing visuals compound rather than compensate: `s2` omits `"one door"` significance and a `135 m` scale reference in speech while showing the same small houseboat with a blank ruler and no human figure; `s3` leaves ritual `"clean"` and `"sevens"` ambiguous verbally while depicting pairs and sevens with identical smiling cat heads; and `s6` drops the sacrifice/covenant payoff verbally while omitting Noah entirely on screen. Only `s4` supplies the dropped spoken unit `"days"` visually (`150 days / UNDER WATER`), though rain strokes cut across it.  
  **Impact:** General viewers cannot grasp why skipped Genesis details matter or disambiguate key facts whether watching with audio or muted.  
  **Action:** Coordinate `story-writer` and `visual-director` passes to clarify `ritually clean`, `sevens`, `150 days`, receding waters, bird outcomes, and covenant subject in words while adding human scale beside the `135 m` ark (`s2`), distinct sacrificial vs non-clean animal silhouettes (`s3`), Noah stepping ashore (`s6`), and unobstructed `s4` text.  
  **Owner:** `story-writer`, `visual-director` | **Sources:** `narration:N-F001 (N5)`, `narration:N-F003 (N4)`, `narration:N-F006 (N1)`, `video:V-006 (V1)`, `video:V-007 (V2)`

- **MC-002** | `cross_modal` (`synthesis_only`) | `major` | `0.0–35.43 s` (`s1–s6`)  
  **Observation:** Although programmed cue timestamps in `src/index.html` align with spoken words (as verified in code by `audio-critic`), `final.mp4` frame inspection proves A/V synchronization breaks in delivery: `immediateRender: false` without initial hidden states exposes deferred elements on scene start and blinks them on their spoken cue (`ONE DOOR` at `11.30 s`, `s3` gold animals at `16.4 s`, `Never again.` at `34.80 s`), white dove `#b2` covers black raven `#b1` for `2.63 s` during `"Noah sends a raven first"`, and partial Whisper alignment starts `"The ark"` caption `~0.19 s` early (`7.35 s` vs `7.54 s`) across the `#age`/`#size` overlap.  
  **Impact:** Viewers see upcoming labels prematurely, experience blinks on emphasized words, and see a white dove contradicting the spoken `"raven first"` line.  
  **Action:** Hide all deferred SVG/HTML elements prior to timeline registration, hide `#b2` until `27.70 s` after `#b1` launches on `"To find land"`, and tighten `s2`/`s4` word alignment.  
  **Owner:** `motion-graphics-designer`, `audio-pipeline` | **Sources:** `video:V-001 (V3)`, `video:V-002 (V1)`, `audio:A-004 (A11)`

- **MC-003** | `cross_modal` (`synthesis_only`) | `major` | `3.3–38.0 s` (`s1–s6`)  
  **Observation:** With music and SFX disabled, five `1.34–1.44 s` digital-zero audio silences coincide with mechanical `S.cut` transitions and frozen stage openings (`s5` frozen `25.03–26.57 s`; `s6` frozen `31.00–32.73 s`), followed by `1.90 s` missing audio packets / `2.57 s` silent tail (`35.43–38.00 s`) over a `2.73 s` frozen end frame (`35.27–38.00 s`, `lag_energy=0.000`).  
  **Impact:** Audio and visual motion simultaneously drop to zero across cuts and at the loop point, creating recurring dead zones in a `38 s` reel.  
  **Action:** Trim Kokoro clip silences so inter-scene pauses are `0.35–0.50 s`, pad muxed audio with `apad` to exact video duration, replace hard cuts with paper wipes or continuous boundary motion, and add ongoing ambient drift across the closing hold.  
  **Owner:** `audio-pipeline`, `motion-graphics-designer` | **Sources:** `audio:A-001 (A5)`, `audio:A-004 (A11)`, `video:V-004 (V3)`, `video:V-008 (V4)`

- **MC-004** | `video` | `major` | `0.0–34.967 s` (`s1–s6`)  
  **Observation:** `IN()` and `tl.fromTo()` set `immediateRender: false` on elements lacking initial `opacity="0"` or initial transforms, causing elements to appear on scene cut, blink off at cue start, and re-enter (`ark1` `0.200 s`, `#age` `4.567 s`, `#ruler`/`300 cubits`/`ONE DOOR` `7.60–11.30 s`, `s3` sevens/headers `13.10–17.12 s`, `#wat` dropping `420 px` in one frame at `19.200->19.233 s`, `#b2` at `27.700 s`, `Never again.` at `34.800 s`).  
  **Impact:** Flickers across every scene spoil upcoming beats and make the `19.20 s` water drop read like a broken render.  
  **Action:** Set initial hidden CSS/SVG states (`opacity: 0; visibility: hidden; #wat y=420`) before timeline registration or selectively use `immediateRender: true` on non-conflicting properties.  
  **Owner:** `motion-graphics-designer` | **Source:** `video:V-001 (V3)`

- **MC-005** | `video` | `major` | `25.033–27.767 s` (`s5`)  
  **Observation:** White dove `#b2` renders opaque at `(300, 560)` directly over black raven `#b1` from `25.033 s` to `27.667 s` under the `"raven"` label; `#b1` separates upward-left at `26.867 s`, then `#b2` blinks off at `27.700 s` and pops back in at `27.767 s`.  
  **Impact:** Contradicts the spoken/titled `"raven"` beat for `2.63 s` and causes visual confusion when the second bird separates.  
  **Action:** Initialize `#b2` with `opacity: 0` until `27.70 s`, animate `#b1` launching cleanly from the ark at `25.2 s`, and add wing-flap animation to both birds.  
  **Owner:** `motion-graphics-designer` | **Source:** `video:V-002 (V1)`

- **MC-006** | `narration` | `major` | `4.45–36.025 s` (`s2–s6`)  
  **Observation:** Narration delivers bare assertions without explaining meaning: `"with one door"` (`s2`) is unexplained; `"clean ones... come in sevens"` (`s3`) leaves ritual `"clean"` and `"sevens"` (individuals vs pairs) ambiguous; `"stays for a hundred and fifty"` (`s4`) drops `"days"` and the `40`-day storm contrast; `s5` omits what happened to the raven and what the olive leaf proved; `s6` omits who makes the promise and what `"never again"` prevents.  
  **Impact:** Non-religious viewers hear rapid plot headlines without understanding why the Genesis details matter.  
  **Action:** Use headroom toward the `45 s` brief target to disambiguate `sevens`, restore `150 days` vs `40 days` rain, explain the raven outcome and olive leaf meaning, and specify who makes the flood promise.  
  **Owner:** `story-writer` | **Source:** `narration:N-F001 (N5)`

- **MC-007** | `narration` | `major` | `0.0–36.025 s` (`s1, s2, s4–s6`)  
  **Observation:** `s1` (`"But Genesis has details the cartoons skip"`) uses a generic meta-teaser without a concrete anomaly, and `s4–s6` spend half the runtime summarizing familiar cartoon plot beats (`40 days` rain, dove with olive leaf, rainbow) without framing Genesis contrasts.  
  **Impact:** Weakens hook specificity and leaves the core `"stranger and more specific than the cartoon"` promise only partly fulfilled.  
  **Action:** Open `s1` with a concrete Genesis surprise (e.g., Noah at age 600 and animals not all boarding in twos) and explicitly contrast omitted details (`150 days`, `raven` before `dove`) in `s4–s5`.  
  **Owner:** `story-writer` | **Source:** `narration:N-F002 (N2)`

- **MC-008** | `narration` | `major` | `13.075–36.025 s` (`s3–s6`)  
  **Observation:** Two causal transitions break: `s4` ends with water covering the mountains and `s5` jumps straight to `"To find land, Noah sends a raven first"` without waters receding; `s3` introduces `"fit for sacrifice"` without closing that thread when Noah lands in `s6`.  
  **Impact:** Unfamiliar viewers lose causal continuity between flood peak and scouting for land, and `s3`'s sacrifice setup hangs unresolved.  
  **Action:** Bridge `s4->s5` with receding water (`"Months later, as the water drops..."`) and connect Noah's landing in `s6` briefly to the sacrifice before the covenant (or trim the sacrifice setup).  
  **Owner:** `story-writer` | **Source:** `narration:N-F003 (N4)`

- **MC-009** | `narration` | `major` | `30.975–38.0 s` (`s1, s6`)  
  **Observation:** `s6` ends purely on the familiar cartoon plot beat (`"a rainbow becomes the promise: never again."`) without returning to or synthesizing `s1`'s skipped-details thesis.  
  **Impact:** Leaves no memorable takeaway connecting the ending back to why the Genesis account differs from popular retellings.  
  **Action:** Reshape the closing line (keeping a `2+ s` hold) so it ties the familiar rainbow back to the stranger survival details in Genesis.  
  **Owner:** `story-writer` | **Source:** `narration:N-F004 (N12)`

- **MC-010** | `audio` | `major` | `3.3–31.25 s` (`s1–s6`)  
  **Observation:** Un-trimmed Kokoro leading (`0.26–0.29 s`) and trailing (`0.56–0.65 s`) silences stack with `0.50 s` `pause.wav` to produce five `1.34–1.44 s` dead-air gaps (`~6.89 s` total across `36.025 s`).  
  **Impact:** Breaks short-form momentum with repeated `1.4 s` silence halts that sound like dropouts in a narration-only mix.  
  **Action:** Trim leading/trailing clip silence in `scripts/build-audio.py` so inter-scene pauses measure a clean `0.35–0.50 s`, then re-derive `timeline.json` and visual cues.  
  **Owner:** `audio-pipeline` | **Source:** `audio:A-001 (A5)`

- **MC-011** | `video` | `major` | `4.97–38.0 s` (`s2–s6`)  
  **Observation:** Stage motion freezes mid-speech at `4.97–7.40 s` (`2.43 s`), `9.07–11.27 s` (`2.20 s`), `25.03–26.57 s` (`1.53 s`), and `31.00–32.73 s` (`1.73 s`), rain streaks freeze over `150 days` (`24.60–25.00 s`), and the end holds completely dead for `2.73 s` (`35.27–38.00 s`, `lag_energy=0.000`) without echoing `s1`.  
  **Impact:** Violates the Anti-Laziness Mandate and `storybook` v3 rules (`max_beat_gap_sec=3.0` and altered-opening ending with continuous drift).  
  **Action:** Add progressive `1.5–2.5 s` micro-beats (`600` count-up, ruler ticks, looped rain fade), apply ambient parallax/wave drift (`Studio.space.drift`), and return to the calmed sea/ark under the rainbow with ongoing drift at the end.  
  **Owner:** `storyboard` | **Source:** `video:V-004 (V3)`

- **MC-012** | `video` | `major` | `4.45–38.0 s` (`s2, s3, s5, s6`)  
  **Observation:** Noah never appears in any scene (`s2` age, `s6` stepping onto dry land); `s2` displays `300 cubits / ≈ 135 METRES` with the generic houseboat and blank ruler without a scale comparison object; `s3` uses identical smiling cat-like circles for both ordinary pairs and clean sacrificial animals.  
  **Impact:** Deprives viewers of concrete visual equivalents for scale, clean-vs-unclean animals, and Noah disembarking.  
  **Action:** Design distinct paper-cut silhouettes for clean sacrificial species (sheep/cattle/doves) vs ordinary pairs, add a human/landmark scale anchor in `s2`, and show Noah stepping ashore in `s6`.  
  **Owner:** `visual-director` | **Source:** `video:V-006 (V1)`

- **MC-013** | `video` | `major` | `32.5–38.0 s` (`s6`)  
  **Observation:** The five `.bow` rainbow arcs (`pathLength="1"`, `stroke-dasharray="1"`) snap instantaneously `0%->100%` in single frames (`32.767–33.500 s`) instead of drawing smoothly, and hover with exposed rounded caps above the green hill at `y=800`.  
  **Impact:** Makes the climactic rainbow reveal pop in crudely and float ungrounded above the terrain.  
  **Action:** Interpolate true pixel arc path lengths (or `Studio.draw`) and extend rainbow endpoints behind the foreground hill layer.  
  **Owner:** `motion-graphics-designer` | **Source:** `video:V-003 (V3)`

- **MC-014** | `video` | `major` | `0.0–38.0 s` (`s1–s6`)  
  **Observation:** Visuals omit `paper-cut` grain, deckle edges, and cutout shadows specified in `brief.json` and `paper-cut.css`, CSS `.ink { stroke: #222; }` overrides SVG `stroke="#fff"` turning wave highlights charcoal on dark blue water (`s1`, `s4`, `s5`), and the un-outlined rainbow clashes with `5 px` black strokes.  
  **Impact:** Fails the `paper-cut` art direction and reduces wave contrast across three scenes.  
  **Action:** Use a dedicated `.wave { stroke: #fff; }` class, apply `#st-deckle`/paper grain and layered cast shadows from `paper-cut.css`, and harmonize rainbow line styling.  
  **Owner:** `visual-director` | **Source:** `video:V-005 (V8)`

### P2 — Medium

- **MC-015** | `narration` | `moderate` | `4.45–30.475 s` (`s2, s4, s5`) — `s2` packs 4 facts into `7.42 s` of speech and all 6 scenes exceed `storybook` v3's `26 words/10 s` cap (`27.7–33.0 words/10 s`) while leaving `7 s` unused under the `45 s` target. **Action:** Expand toward `~45 s` to separate `s2` beats and pace every scene `<= 26 words/10 s`. **Owner:** `story-writer` (`narration:N-F005 (N7)`).
- **MC-016** | `narration` | `moderate` | `0.18–18.425 s` (`s1, s3`) — Under `"no religious knowledge assumed"`, `s1` omits framing `Genesis` as the biblical book and `s3` leaves `"the clean ones"` unclarified as ritually approved animals. **Action:** Clarify `"the book of Genesis"` and `"ritually clean animals, fit for sacrifice"`. **Owner:** `story-writer` (`narration:N-F006 (N1)`).
- **MC-017** | `narration` | `moderate` | `4.45–12.575 s` (`s2`) — `"about a hundred and thirty-five metres"` lacks a familiar everyday spatial comparison object. **Action:** Add a concrete scale anchor (`e.g., longer than a football pitch`). **Owner:** `story-writer` (`narration:N-F007 (N6)`).
- **MC-018** | `audio` | `moderate` | `4.74–29.91 s` (`s2–s5`) — Raw `1.15x` Kokoro `am_adam` flattens numerical twists (`s2`, `s4`) and rushes `s5` active speech at `233.4 WPM` (`216.7 WPM` active average). **Action:** Test `1.05x–1.10x` pacing, smart-prosody phrasing, or a warmer storyteller voice (`am_michael` / `af_bella`). **Owner:** `voice-director` (`audio:A-002 (A4)`).
- **MC-019** | `audio` | `moderate` | `0.0–36.025 s` (`s1–s6`) — `mix.wav` drops to `-200 dBFS` digital zero (`15.53%` digital silence, `-87/-90 dBFS` internal pauses) with abrupt synthetic attacks at `0.28 s`, `25.28 s`, `31.25 s`. **Action:** Add subtle room tone (`-55` to `-60 dBFS`) across pauses or an optional dim warm bed (`-26` to `-28 dBFS`). **Owner:** `audio-pipeline` (`audio:A-003 (A3)`).
- **MC-020** | `audio` | `moderate` | `7.35–38.0 s` (`s2, s4, s6`) — AAC stream `#0:1` ends at `36.100 s` vs `38.000 s` video (`1.90 s` missing packets), and partial Whisper alignment starts `"The ark"` caption `~0.19 s` early (`7.35 s` vs `7.54 s`). **Action:** Append `apad=whole_dur` in `scripts/studio.py` muxing and tighten numeric-scene word alignment. **Owner:** `audio-pipeline` (`audio:A-004 (A11)`).
- **MC-021** | `video` | `moderate` | `19.233–25.0 s` (`s4`) — Dropped `ark4` (`y≈940–1080 px`) sits behind the lower-lane caption (`19.233–20.300 s`) while diagonal rain strokes cut across `"40 days / OF RAIN"` and `"150 days / UNDER WATER"`. **Action:** Raise `#wat` initial `y` (or set `s4` `caption_lane: upper`) and keep rain paths clear of headline boxes. **Owner:** `composition` (`video:V-007 (V2)`).
- **MC-022** | `video` | `moderate` | `0.0–38.0 s` (`s1–s6`) — Single locked orthographic camera (zero punch-ins for `ONE DOOR` or `olive leaf`, no parallax), `5/5` identical `S.cut` transitions despite brief's `"paper wipes"`, and `14/20` `from-below` entrances at `0.20 s` median. **Action:** Add scale punch-ins, vary entrance choreography, add parallax drift, and use paper wipes or shared-horizon match cuts. **Owner:** `visual-director` (`video:V-008 (V4)`).
- **MC-023** | `video` | `moderate` | `7.6–38.0 s` (`s2, s3, s6`) — `ark6` (`x=539–700, y=832–929`) intrudes on Reels' lower-right UI rail (`x>633.6, y>665.6`), while `ONE DOOR` (`x=681`) and the 7th gold animal (`x=658`) exceed `safe-right` (`648 px`). **Action:** Pull `ark6`, `ONE DOOR`, and the 7th animal inside `x<=630–640 px`. **Owner:** `platform-layout` (`video:V-009 (V11)`).
- **MC-024** | `video` | `moderate` | `0.0–38.0 s` (`s1–s6`) — Unbundled fallback fonts (`Georgia`, `Helvetica Neue`) trigger HyperFrames font substitution instead of `paper-cut.css` bundled fonts, and `s5` jumps header alignment (`x=150` to `x=360`). **Action:** Use `--font-display` / `--font-text` tokens and align `s5` labels on a consistent grid. **Owner:** `composition` (`video:V-010 (V7)`).

### P3 — Polish

- **MC-025** | `video` | `polish` | `0.9–7.7 s` (`s1, s2`) — `s1` `'WHAT THE CARTOONS SKIP'` touches bobbing `ark1` roof peak (`1.967 s`), and `s2` `#age` overlaps incoming `#size` (`7.600 s`). **Action:** Raise `s1` title block `~35 px` and finish `#age` exit by `7.55 s`. **Owner:** `composition` (`video:V-011 (V2)`).
- **MC-026** | `audio` | `polish` | `0.0–36.025 s` (`s1–s6`) — Mono AAC (`-17.0 LUFS`, `-1.4 dBTP` slightly past `TP=-1.5`). **Action:** Use two-pass loudnorm (`-16.0 LUFS / <= -1.5 dBTP`) and dual-mono stereo (`-ac 2`). **Owner:** `audio-mix` (`audio:A-005 (A10)`).
- **MC-027** | `narration` | `polish` | `25.025–36.025 s` (`s5, s6`) — Consecutive `"Then..."` openings flatten voice momentum. **Action:** Replace at least one `"Then"` with a causal or contrasting bridge. **Owner:** `story-writer` (`narration:N-F008 (N9)`).

## 5. Cross-modal diagnosis

- **Code-cue alignment vs. rendered A/V sync (`MC-002`):** `audio-critic` verified from `src/index.html` that programmed GSAP cue timestamps (`4.72 s`, `11.30 s`, `26.4–29.4 s`, `34.78 s`) match acoustic speech bursts. However, `video-critic`'s direct frame inspection of `final.mp4` overrides source-code intent: `immediateRender: false` without initial `opacity="0"` renders those elements early and blinks them at their spoken cue—most destructively in `s5` (`25.033–27.667 s`), where the white dove `#b2` obscures the black raven `#b1` during `"Noah sends a raven first"`, and in `s2` (`7.35 s`), where `words.json` alignment stretch flashes `"The ark"` caption `~0.19 s` early across the `#age`/`#size` overlap.
- **Silent cut gaps + frozen visuals (`MC-003`):** Because `project.json` disables music and SFX, the five `1.34–1.44 s` digital-zero silences (`A-001`) at hard scene cuts coincide with delayed, static scene openings (`s5` `25.03–26.57 s`, `s6` `31.00–32.73 s`), while audio ends `1.90 s` before video (`2.57 s` silent tail) over a `2.73 s` completely frozen end hold (`35.27–38.00 s`). Both sound and motion drop out together at transitions and at the loop boundary.
- **Compounded comprehension gaps & sound-off legibility (`MC-001`):** Spoken script omissions (`one door`, ritual `clean`, `sevens`, `135 m` scale, `raven` outcome, `Noah` / covenant subject) coincide with uninformative or missing visuals (no Noah figure, no scale object, identical cat icons for clean vs ordinary animals), leaving general and muted viewers unable to disambiguate the Genesis details. The lone partial cross-modal rescue occurs in `s4`, where on-screen `"150 days / UNDER WATER"` supplies the unit `"days"` omitted in speech—though diagonal rain dashes cross the text and captions cover `ark4`.
- **Shared miss on the brief's `"storybook, paper-cut, warm, curious"` tone:** After `s1`'s conversational hook, narration flattens into `"Then..."` plot summary (`N-F002`, `N-F008`), raw `1.15x` TTS under-inflects numerical twists (`A-002`) amid `-200 dBFS` silences (`A-003`), and visuals deliver flat untextured vectors with hard cuts (`V-005`, `V-008`).

## 6. Fix order

1. **Research & Story Rewrite (`story-writer`, `technical-researcher`):** Verify Genesis 6–9 claims (`sevens` vs seven pairs, 150-day timeline, `~0.45 m` cubit factor), then rewrite `src/narration.json` and `storyboard.json` toward `~45 s` to resolve `MC-001`, `MC-006–MC-009`, `MC-015–MC-017`, `MC-027` (`<= 26 words/10 s` per scene), and sign off `qa/story-review.json`.
2. **Voice Synthesis & Audio Pipeline (`voice-director`, `audio-pipeline`, `audio-mix`, depends on 1):** Re-voice at `1.05x–1.10x` (or warmer voice/prosody), trim clip silences to `0.35–0.50 s` pauses, add subtle room tone (or optional dim bed), tighten `words.json` alignment, and update `scripts/studio.py` muxing (`apad`, two-pass `-16.0 LUFS`, `-ac 2`) to resolve `MC-002`, `MC-003`, `MC-010`, `MC-018–MC-020`, `MC-026`.
3. **Art Direction, Asset & Safe-Area Redesign (`visual-director`, `composition`, `platform-layout`, depends on 1):** Restore `paper-cut.css` grain/shadows/bundled fonts, fix `.ink` wave overrides, draw distinct clean vs ordinary animal silhouettes plus Noah and a `135 m` scale object, ground rainbow arcs behind the hill, clear `s4` caption/rain collisions, and pull `ark6`/`ONE DOOR`/7th animal inside Reels safe zones (`MC-001`, `MC-012`, `MC-014`, `MC-021–MC-025`).
4. **Animation Fixes, Progressive Beats & Word Re-Timing (`motion-graphics-designer`, `storyboard`, depends on 2 & 3):** Set initial hidden states prior to timeline registration (fixing all `immediateRender: false` blinks, `#wat` drop, and `#b2`-over-`#b1`), animate smooth rainbow drawing and bird flaps, add `1.5–2.5 s` micro-beats, camera punch-ins, paper-wipe/match-cut transitions, and continuous ambient drift through an altered-opening ending snapped to new `words.json` (`MC-002–MC-005`, `MC-011`, `MC-013`, `MC-022`, `MC-025`).
5. **Post-Edit Verification Gate (`qa`, `video-assembler`, depends on 4):** Run `studio.py validate noahs-ark`, `frame-review.py`, `motion-qa.py`, `studio.py build noahs-ark`, and final QA gates under `session-guard.py`.

## 7. Coverage and limitations

- **Target/version:** `projects/history/noahs-ark/renders/portrait/final.mp4` (`720x1280`, `30 fps`, `38.0 s`, `instagram-reels` `short`, `storybook` v3 / `paper-cut`, current render matching `visuals.stamp.json` fingerprint `cac323255eddab470e06ce133f2b9839cdbce6ebe4c6b1edadafa717194c3780`).
- **Specialist execution:** `parallel` — all three specialist critics (`video`, `audio`, `narration`) ran concurrently and independently before synthesis.
- **Video:** `complete` (`high` confidence) — extracted and inspected all `1140` frames (`128` sampled timestamps across `s1–s6`, `6` motion sequences), `ffprobe`, DOM/tween probes under `session-guard`, `videoscan.py`, `tweens.py`, `colorscience.py`, and `studio.py validate/renders/script`.
- **Audio:** `complete` (`high` confidence) — direct multimodal listening across full `36.025 s` extracted `mix.wav` and `s1–s6` segments, plus `ffprobe`, `ffmpeg` (`ebur128`, `astats`, `silencedetect`), `.venv/bin/earshot measure`, and stem edge inspection.
- **Narration:** `complete` (`medium` confidence) — verified delivered wording directly against `final.mp4` via Whisper `small.en` ASR (`0.9925` PCM correlation with `narration-full.wav`), `captions/noahs-ark.vtt`, `audio/words.json`, `audio/timeline.json`, `brief.json`, `storyboard.json`, and `storybook.json`.
- **Unresolved disagreements:** Resolved code-vs-render sync discrepancy (`audio-critic` Strength #4 based on `src/index.html` cues vs `video-critic` `V-001`/`V-002` rendered frames) in favor of direct rendered-frame evidence (`MC-002`).
- **Not assessed:** Genesis 6–9 primary-text accuracy (`N11`, `5%` weight; no `research.json`/`research.md` exists because `brief.json` set `research.required: false`), `qa/story-review.json` / `beatmap.json` (absent), music & SFX (`A7–A9`, `not_applicable` per `project.json`), and landscape/square formats (unconfigured/unrendered).

## 8. Specialist artifacts

- Video report: `projects/history/noahs-ark/qa/media-review/video-review.json`
- Audio report: `projects/history/noahs-ark/qa/media-review/audio-review.json`
- Narration report: `projects/history/noahs-ark/qa/media-review/narration-review.json`
- Consolidated JSON: `projects/history/noahs-ark/qa/media-review/media-review.json`
