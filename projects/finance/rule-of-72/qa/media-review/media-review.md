# Media Review — The Rule of 72 (`rule-of-72`)

## 1. Verdict

**Overall:** usable with revisions  
**Release recommendation:** revise before release  
**Review status:** complete  
**Confidence:** high  

*The Rule of 72* portrait final render (`projects/finance/rule-of-72/renders/portrait/final.mp4`, 720×1280 @ 30 fps, 52.17 s) is structurally viable, technically clean (`-17.1 LUFS` EBU R128 within `-16 ± 2 LU`, `-1.4 dBTP`, zero clipping or blank frames), and anchored by a clear short-form script (`82.4/100`) and intelligible narration (`71.4/100`), with zero P0 blockers. However, five major visual defects (`60.84/100`) and two cross-modal friction zones require targeted revisions before release: the `s1` hook caption obscures the bottom of the ring clock (`1.60–2.48 s`), two text collisions hit hero typography (`39.27 s` overlapping headers and red monument rules slicing through Playfair Display oldstyle `'24'` and `'7.5×'`), both `s1->s2` and `s2->s3` match-cuts break continuity, `s5` leaves large portrait dead zones and stalls for `~3.07 s` at `YEAR 0`, and the `s5–s6` climax suffers combined narrative, mix, and foley crowding. Coverage is complete across all three domains on the current render; only landscape/square variants (not configured in `project.json`), physical phone-speaker playback, and external literature outside `research/figures.py` remain unassessed.

## 2. Domain scorecard

| Domain | Score | Specialist status | Confidence | Main issue |
|---|---:|---|---|---|
| Visual | 60.84/100 (6.08/10, 95% weight; V10 N/A) | complete | high | Hook caption and 39.27 s title collisions, oldstyle underline strikethrough, broken match-cuts, and 3 s `s5` static setup |
| Audio | 71.4/100 (7.14/10, 100% weight) | complete | high | Un-ducked `s6` sub-heavy bed swell, dense `s3`/`s5`/`s6` tick-chime clutter under speech, and uneven inter/intra-scene pauses |
| Narration | 82.4/100 (8.24/10, 100% weight) | complete | high | Unreconciled `$16k`/`8×` vs `$15,179`/`7.47×` figures, omitted `6%` in `s3`, ambiguous `'each one'` in `s5`, and unspoken compounding limits |

## 3. What works

- **Immediate zero-bloat short-form hook (`0.22–4.00 s`, `s1`, Narration `N2`):** Opens straight into the core question and usable rule in 11 spoken words (*"When will your money double? Divide seventy-two by your interest rate."*) with no clickbait or throat-clearing.
- **Unifying doubling-clock metaphor (`0.0–49.5 s`, `s1–s5`, Video `V1`, Audio `A7`):** Maps interest rate to angular lap speed (`one lap = money doubled`) across single-rate proof (`s2`), 1:2:4 speed comparison (`s3`), and 24-year bars (`s5`), echoed by a 96 BPM clock bed and ascending `C5–E5–G5–C6` doubling chimes.
- **Crisp intelligibility and accurate numbers (`0.22–48.95 s`, `s1–s7`, Audio `A1`, `A2`):** `am_adam` delivers all 116 words without splice clicks (`-21.4` to `-20.9 LUFS` per scene) and pronounces rates, dollar figures, and the seven divisors accurately.
- **Clean technical delivery (`0.0–52.17 s`, Audio `A6`/`A10`, Video `V12`):** Meets EBU R128 loudness (`-17.1 LUFS`, LRA `3.1 LU`, `-1.4 dBTP`, 0 clipped samples) and outputs a clean 720×1280 30 fps H.264 stream (1565 frames) with zero blank or corrupted frames.
- **Data-journalism palette and mathematical honesty (`4.8–52.13 s`, Video `V7`/`V8`, Narration `N11`):** Fixed color+label encoding (`3%` ultramarine, `6%` marigold, `12%` green, `72` vermilion), `$0` bar baselines, `9.006`-year annotation (`s4`), and closing estimate footnotes match `research/figures.py` calculations.
- **Smart 24-year LCM framing and scope (`26.75–43.42 s`, `s5–s6`, Narration `N3`/`N5`/`N6`):** Uses `$1,000` over 24 years (`1`, `2`, and `4` doublings), isolates *"four doublings, not one"* (`s6`) without jargon, and maintains strict single-mechanism discipline per `qa/story-review.json`.
- **Tight `words.json` cue locking (`4.3–50.2 s`, Video `V3`, Audio `A9`/`A11`):** Lap pops (`4.30 s`, `11.26 s`, `49.05 s`), equation ticks, divisor taps, `7.5×` roll-up ratchet (`41.83–43.13 s`), and closing UI taps align to spoken triggers with zero forbidden transition whooshes.

## 4. Prioritized problems

### P1 — High impact

- **MC-001 (`cross_modal`, major, `26.48–43.42 s`, `s5–s6`):**  
  - *Observation:* Three-way friction converges on the centerpiece 24-year proof and climax: `s5` opens after a `1.52 s` cut gap (`A-003`) with an ambiguous `'each one'` pronoun (`N-F3`), `0.22–0.26 s` late entrance taps (`A-005`), and a `~3.07 s` dimmed `YEAR 0` hold (`V-005`) beneath an overflowing `'interest added yearly'` header (`V-008`, `N-F4`); during `29.66–43.42 s`, speech pairs `'four times'` (`$16,000` / `8×` mentally) with exact `'$15,179 / over seven times'` without reconciliation (`N-F1`) while `~60` SFX onsets in 8 s (`-15.39 dBFS` peak under `'over fifteen thousand'`, `-14.0 dBFS` raw peak under `'money'`, `A-002`), an un-ducked bed peak at `40.429 s` (`A-001`), `0 ms` clause joins (`A-003`), and narrow climax prosody (`LRA 3.2 LU`, `A-004`) crowd the exact payoff figures.  
  - *Impact:* Blunts comprehension and emotional punch on the core *"small surprise at the end"* promised by `brief.json`.  
  - *Action:* Clarify the `s5–s6` script first (`3%, 6%, 12%`, `'about'`, `'almost four times'`, compounding); animate `s5` deposits across `26.5–29.5 s`; add speech-reactive bed ducking, thin `s5`/`s6` tick/chime peaks under speech, and frame climax numerals with brief breath pauses and vocal lift.  
  - *Owner:* `story-writer` (with `visual-director`, `voice-director`, `audio-mix`, `real-sfx`) · *Sources:* `N-F1` (`N5`), `N-F3` (`N1`), `N-F4` (`N11`), `V-005` (`V2`), `V-008` (`V11`), `A-001` (`A8`), `A-002` (`A9`), `A-003` (`A5`), `A-004` (`A4`).

- **MC-002 (`video`, major, `1.60–2.48 s`, `s1`):**  
  - *Observation:* The mid-lane hook caption `'Divide seventy-two'` (`scale 1.15`, bottom `819 px`) wraps onto two lines, raising its dark plate to `y≈674 px` and covering the bottom of the ring clock, the 6 o'clock tick, and the sweeping black progress dot.  
  - *Impact:* Obscures the primary moving visual element right as the core formula lands in the opening hook.  
  - *Action:* Split the cue into single-line phrases or raise the `s1` ring clock center (e.g., `HY=490 px` or adjust caption lane) so the two-line plate clears the 6 o'clock tick with margin.  
  - *Owner:* `platform-layout` · *Source:* `V-001` (`V2`).

- **MC-003 (`video`, major, `39.20–39.33 s`, `s6`):**  
  - *Observation:* The outgoing `s5` header (`'Each: $1,000 for 24 years / interest added yearly'`, fading out `39.00–39.30 s`) directly overlaps the incoming `'rate ×4'` bracket header (`39.20–39.65 s`) at `y≈140–215 px`, visibly colliding at `39.27 s`.  
  - *Impact:* Creates an illegible double-exposed title clash at the start of the payoff scene.  
  - *Action:* Start `OUT(P6.head)` at `38.75 s` (completing by `39.00 s`) or delay `IN(br)` until `P6.head` reaches opacity `0`.  
  - *Owner:* `motion-graphics-designer` · *Source:* `V-002` (`V7`).

- **MC-004 (`video`, major, `13.20–44.83 s`, `s3, s6`):**  
  - *Observation:* In `s3` (`'24'`, `'12'`, `'6'`) and `s6` (`'7.5×'`), `.mcol` shrinks gap to `6 px` while `.st-monument-val` renders Playfair Display oldstyle figures (`'4'` and `'5'` descenders) inside `line-height: 0.95`, causing the red `.st-monument-rule` bar to slice directly through the numerals.  
  - *Impact:* Visibly strikes through and degrades legibility of the film's largest hero numeric takeaways.  
  - *Action:* Apply `font-variant-numeric: lining-nums tabular-nums` on `.st-monument-val` and increase `line-height` / `.mcol` gap (`14–18 px`) so `.st-monument-rule` sits cleanly below all numerals.  
  - *Owner:* `runtime` · *Source:* `V-003` (`V7`).

- **MC-005 (`cross_modal`, major, `12.23–26.48 s`, `s3–s4`):**  
  - *Observation:* Spoken omissions in `s3` and `s4` rely on visual elements that simultaneously break or vanish too fast: `s3` speech skips `6%` (`3% -> 12%`, `N-F2`) while the visual `6%` pill vanishes on cut and re-fades `0.30 s` late (`V-004`), its counter rolls early (`V-009`), and red rules strike `'24'`/`'12'`/`'6'` (`V-003`); `s4` delivers 7 divisors in `2.62 s` without speaking `'whole years'` (`N-F5`), leaving that takeaway solely to `'whole years, no decimals'`, which collides with `tag8` at `25.85–25.95 s` and stays clear for only `~0.55 s` (`V-009`).  
  - *Impact:* Viewers lose the `2×` intermediate anchor in `s3` and the practical mental-math reason for divisibility in `s4` across both modalities.  
  - *Action:* Speak `'Six percent? Twelve.'` in `s3` and add a short `'whole years'` clause in `s4`, while carrying the `6%` pill across `s2->s3`, fixing `.st-monument-rule` spacing, and extending unobstructed dwell on `'whole years, no decimals'`.  
  - *Owner:* `story-writer` (and `motion-graphics-designer`) · *Sources:* `N-F2` (`N4`), `N-F5` (`N7`), `V-004` (`V5`), `V-009` (`V7`), `V-003` (`V7`).

- **MC-006 (`video`, major, `4.80–12.65 s`, `s1, s2, s3`):**  
  - *Observation:* At `s1->s2` (`4.83 s`), the coin snaps back from `$2,000` to `$1,000`, the 25% black arc resets to `0%`, and the ring sits unlabeled until `6%` enters at `5.14 s`. At `s2->s3` (`12.23 s`), the `6%` pill vanishes on cut only to fade back in `0.30 s` later while `$2,000` fades out mid-shrink.  
  - *Impact:* Breaks both storyboarded match-cuts, making `s1->s2` feel like a backward reset and `s2->s3` feel redundantly rebuilt.  
  - *Action:* Avoid resetting mid-lap state across `s1->s2` (or use a deliberate reset/wipe), and carry the `6%` pill continuously into `s3`'s center column.  
  - *Owner:* `motion-graphics-designer` · *Source:* `V-004` (`V5`).

- **MC-007 (`video`, major, `26.48–38.75 s`, `s1, s2, s5, s6, s7`):**  
  - *Observation:* Portrait layouts leave the lower third mostly bare above captions (`3–17%` content occupancy, including a `~300 px` `y=408–700 px` gap in `s5`/`s6`), and `s5` holds all three columns dimmed at `YEAR 0 / $1,000` for `~3.07 s` (`26.48–29.55 s`) with only faint gridlines and a `6%` header bounce.  
  - *Impact:* Underuses vertical portrait canvas and creates a visually stagnant 3-second opening stretch in the anchor payoff scene.  
  - *Action:* Stretch `s5`/`s6` plot vertical height downward toward `y≈880 px` keeping rings closer to bars, and animate individual column deposits/highlights across `26.5–29.5 s`.  
  - *Owner:* `visual-director` · *Source:* `V-005` (`V2`).

### P2 — Medium

- **MC-008 (`narration`, moderate, `29.67–43.42 s`, `s5, s6`):** `src/narration.json` drops `'about'` on `$2,000`/`$4,000` and pairs `'Twelve percent, four times'` (`$16,000` / `8×`) directly with `'$15,179'` / `'Over seven times'` (`7.47×`) without reconciliation. *Action:* Qualify `$2,000`/`$4,000` with `'about'` and phrase 12% as `'almost four times—just over fifteen thousand'` / `'almost four doublings'`. *Owner:* `story-writer` · *Source:* `N-F1` (`N5`).
- **MC-009 (`narration`, moderate, `12.54–16.98 s`, `s3`):** Spoken narration skips `6%` (`12 years`) between `3%` and `12%` (`4×` jump) immediately before concluding `'Double the rate, halve the wait'`. *Action:* Insert `'Six percent? Twelve.'` between `3%` and `12%`. *Owner:* `story-writer` · *Source:* `N-F2` (`N4`).
- **MC-010 (`narration`, moderate, `25.00–29.26 s`, `s4, s5`):** `s5` opens with the bare pronoun `'Give each one...'` directly after `s4`'s seven divisors (`2, 3, 4, 6, 8, 9, 12`), creating a brief referent ambiguity until `3%/6%/12%` are named. *Action:* Replace `'each one'` with `'three, six, and twelve percent'`. *Owner:* `story-writer` · *Source:* `N-F3` (`N1`).
- **MC-011 (`narration`, moderate, `0.22–48.95 s`, `s1, s2, s5, s7`):** Spoken narration omits `'compounding'`/`'reinvested'` and closes unqualified (`'Every interest rate is a clock'`), leaving `'interest added yearly'` and `'Estimate: 6% is really 11.9 years.'` visual-only. *Action:* State compounding briefly in `s2` and everyday-rate scope in `s7`. *Owner:* `story-writer` · *Source:* `N-F4` (`N11`).
- **MC-012 (`audio`, moderate, `38.75–44.33 s`, `s6`):** `bed.wav` has zero speech-reactive ducking—peaking at `-20.1 dBFS` raw at `40.429 s` (`13.3 dB` below voice RMS in `s6`)—and places `95%` of its energy `<220 Hz` (`centroid 154 Hz`, `mid -28.4 dB`), leaving mostly the 96 BPM `1900/2600 Hz` shaker on mobile speakers. *Action:* Add `~3–4 dB` voice-triggered ducking, add `250–800 Hz` warmth, and soften/thin the shaker under speech. *Owner:* `audio-mix` · *Source:* `A-001` (`A8`).
- **MC-013 (`audio`, moderate, `29.66–43.42 s`, `s3, s5, s6`):** `s5` fires `~60` SFX onsets in `8 s` (`-15.39 dBFS` peak under speech), `s6`'s 26-tick ratchet peaks at `-14.0 dBFS` raw (`43.137 s`) directly under `'money'`, `s3` packs `22 ticks + 4 chimes` in `4.5 s`, and `scratch()` cues (`8.30 s`, `27.27 s`) sound synthetic. *Action:* Thin `year_ticks` (`6–8` max or `<1.8 kHz`), tame upper bell partials, lower `s5`/`s6` SFX peaks `3–5 dB`, and replace noise `scratch()` with softer paper/pen foley. *Owner:* `real-sfx` · *Source:* `A-002` (`A9`).
- **MC-014 (`audio`, moderate, `15.15–48.95 s`, `s2–s7`):** Intra-scene sentence transitions connect with `0.000 s` gaps (`'Just six. Double'`, `'two thousand. Six'`, `'four thousand. Twelve'`, `'not one. Over'`) and `s7` rushes at `218.7 WPM` (`speed=1.12`), while un-trimmed Kokoro trailing silences (`0.61–0.91 s`) stack onto `pause.wav` (`0.50 s`) for uniform `1.50–1.69 s` scene gaps. *Action:* Trim Kokoro silences to `~0.10–0.15 s` (tuning scene gaps to `~0.4–0.7 s`), add `0.15–0.25 s` intra-scene pauses, and reduce `s7` speed to `~1.00–1.05`. *Owner:* `voice-director` · *Source:* `A-003` (`A5`).
- **MC-015 (`audio`, moderate, `36.11–48.95 s`, `s5, s6, s7`):** Climax lines (`'over fifteen thousand'`, `'Over seven times the money'`) remain flat within a narrow `3.2 LU` LRA envelope, `s4` reads divisors mechanically, and `s7` closes too briskly. *Action:* Re-pace/regenerate `s5–s7` with pre-payoff pause punctuation and `~1.0x` closing speed for warm finality. *Owner:* `voice-director` · *Source:* `A-004` (`A4`).
- **MC-016 (`video`, moderate, `0.00–52.17 s`, `s1, s2, s7`):** CSS text boxes (`.kick`, `.slot`, `#ask7`, `#fn7a/b`) center at `x=345.5 px` while SVG rings/pills center at `HX=360 px` (`14.5 px` mismatch). *Action:* Center `HX` and ring pills at `x=346 px` or apply symmetric margins. *Owner:* `composition` · *Source:* `V-006` (`V2`).
- **MC-017 (`video`, moderate, `0.00–52.17 s`, `s1–s7`):** Camera stays on one static orthographic plane across all 7 scenes (`2–4%` slow drifts only, zero push-ins or close-ups). *Action:* Add motivated framing shifts on key reveals (`12%` breakout and `7.5×` reveal). *Owner:* `visual-director` · *Source:* `V-007` (`V4`).
- **MC-018 (`video`, moderate, `28.24–44.83 s`, `s5, s6`):** Outward `1.03x`/`1.06x` scaling pushes `'Each: $1,000 for 24 years'`, `'$0'`, `'$2k'`, `'$4k'`, and `'$8k'` outside portrait safe bounds, `'$2k'` crowds `'$1,000'`, and `s6` drops the `$8k` gridline leaving `$15,179` uncalibrated above `$4k`. *Action:* Inset `s5`/`s6` plot margins `14–18 px` inside safe bounds, separate `'$2k'` from `'$1,000'`, and retain a top reference line (`$12k`/`$16k`). *Owner:* `platform-layout` · *Source:* `V-008` (`V11`).
- **MC-019 (`video`, moderate, `18.23–26.48 s`, `s3, s4`):** `s4` `OUT(tag8)` collides with `IN(stamp)` at `25.85–25.95 s` (`top 798 px`), leaving `'whole years, no decimals'` clear for `~0.55 s`; dimmed ledger pills drop to `0.34` opacity; `s3` equations are small (`30 px`) and `6%` rolls early. *Action:* Separate `tag8`/`stamp` cleanly, reveal `'whole years, no decimals'` earlier, and raise dimmed ledger opacity to `~0.45`. *Owner:* `motion-graphics-designer` · *Source:* `V-009` (`V7`).
- **MC-020 (`video`, moderate, `3.65–52.17 s`, `s1, s2, s5, s7`):** Coins only change text (`$1,000->$2,000`) rather than multiplying/splitting as specified in `brief.json` and vanish in `s3–s6`, while `s7` stops mid-lap at `~2:24` o'clock on `$2,000` instead of looping back to `12:00 / $1,000`. *Action:* Visually split/stack coins on laps (or mark doubling steps on `s5` bars) and resolve `s7`'s ring cleanly to `12:00`. *Owner:* `storyboard` · *Source:* `V-010` (`V9`).

### P3 — Polish

- **MC-021 (`audio`, polish, `26.53–40.95 s`, `s5, s6`):** In `s6`, four staggered chimes fire (`40.41–40.95 s`) while `'12% ×2 ×2 ×2 ×2'` fades in as a single block; in `s5`, three column taps (`26.745–26.985 s`) lag column entrances (`26.525–26.725 s`) by `0.22–0.26 s`. *Action:* Stagger `'×2'` glyphs visually or replace the 4-chime cascade with one chord, and shift `s5` taps to `26.525/26.625/26.725 s`. *Owner:* `real-sfx` · *Source:* `A-005` (`A11`).
- **MC-022 (`audio`, polish, `49.15–52.15 s`, `s7`):** Double bed fade-out (`bed.wav` `49.15–52.15 s` + `studio.py` `50.15–52.15 s`) drops the last `0.643 s` (`51.507–52.150 s`) below `-45 dBFS` before the visual hold ends. *Action:* Keep `bed.wav` full level until `50.15 s` so `studio.py` owns one fade-out (or shorten `fade_out_sec` to `~1.2 s`). *Owner:* `audio-mix` · *Source:* `A-006` (`A8`).
- **MC-023 (`narration`, polish, `19.22–25.23 s`, `s4`):** Packs 9 numbers (7 divisors in `2.62 s`) into one 19-token sentence without speaking the `'whole years'` benefit. *Action:* Add a closing clause such as `"...keeping the math in whole years."` *Owner:* `story-writer` · *Source:* `N-F5` (`N7`).
- **MC-024 (`narration`, polish, `0.22–48.95 s`, `s1, s7`):** `'clock'` appears only in `s1` on-screen text (`'Money has a clock.'`) and is spoken for the first time in `s7`. *Action:* Optionally weave `'clock'` into `s1`/`s2` speech for full audio-only bookending. *Owner:* `story-writer` · *Source:* `N-F6` (`N6`).
- **MC-025 (`video`, polish, `26.48–44.83 s`, `s5, s6`):** `frame-review.py` reports 2 DOM `text_overlap` line-box warnings between `'YEAR'` and numeric counters (`~4 px` visual gap), and `studio.py validate` notes `_studio/studio-motion.js` differs from `src/studio/studio-motion.js`. *Action:* Nudge `'YEAR'` up `2 px` (`y=-11`) and counter down `2 px` (`y=27`), and run `studio.py upgrade`. *Owner:* `QA` · *Source:* `V-011` (`V12`).

## 5. Cross-modal diagnosis

- **Visual-only crutches break where picture collides or cuts away (`s1`, `s3`, `s4`, `s5`):** The narration repeatedly delegates essential context or takeaways solely to on-screen graphics: `s1` leaves `'Money has a clock.'` visual-only (`N-F6`) while the `'Divide seventy-two'` caption clips the lower ring clock (`1.60–2.48 s`, `V-001`); `s3` omits `6%` in speech (`N-F2`) expecting the center visual column to bridge `3% -> 12%`, yet the `6%` pill vanishes at `12.23 s` (`V-004`), rolls early (`V-009`), and sits beneath red rules slicing `'24'/'12'/'6'` (`V-003`); `s4` delegates the practical reason for 72's divisors to `'whole years, no decimals'` (`N-F5`), which collides on entry (`25.85–25.95 s`) and holds cleanly for only `~0.55 s` (`V-009`); and `s5` leaves compounding solely to `'interest added yearly'` (`N-F4`) inside a header that scales outside safe bounds (`V-008`) and collides with `'rate ×4'` at `39.27 s` (`V-002`).
- **Climax multi-modal congestion (`26.48–43.42 s`, `s5–s6`):** Just when the viewer needs clear mental grounding to switch from 7 divisors to 3 rates and reconcile Rule-of-72 doublings (`$16,000 / 8×`) against exact annual compounding (`$15,179 / 7.47×`, `N-F1`), `s5` opens with a `1.52 s` gap (`A-003`), ambiguous `'each one'` (`N-F3`), `0.24 s`-late taps (`A-005`), and a `~3.07 s` dimmed `YEAR 0` hold (`V-005`), then fires `~60` bright SFX events in `8 s` (`A-002`), un-ducked bed swells peaking at `40.429 s` (`A-001`), `0 ms` sentence joins (`A-003`), and narrow climax prosody (`A-004`) over the missing `$8k` benchmark (`V-008`) and struck-through `'7.5×'` (`V-003`).
- **Foley granularity & ending cushion (`40.41–40.95 s`, `51.51–52.15 s`):** In `s6`, four staggered chimes imply sequential reveals while `'12% ×2 ×2 ×2 ×2'` enters as one block (`A-005`). At the end of `s7`, the double bed fade-out drops audio below `-45 dBFS` at `51.507 s` (`0.643 s` early, `A-006`) while the visual ring stops mid-lap at `~2:24` o'clock rather than resolving to `12:00` (`V-010`).

## 6. Fix order

1. **Revise script wording (`story-writer`, independent first):** Speak `'Six percent? Twelve.'` in `s3`, replace `'each one'` with `'three, six, and twelve percent'` in `s5`, qualify `$2,000`/`$4,000` with `'about'` and reconcile `s5–s6` (`'almost four times—just over fifteen thousand'` / `'almost four doublings'`), weave compounding/scope into `s2`/`s7`, and optionally add `'whole years'` (`s4`) and `'clock'` (`s1`/`s2`) (`MC-001`, `MC-005`, `MC-008`–`MC-011`, `MC-023`, `MC-024`).
2. **Re-synthesize & re-time voice (`voice-director`, depends on #1):** Trim Kokoro trailing silences to `~0.10–0.15 s` before `pause.wav` (`~0.4–0.7 s` gaps), add `0.15–0.25 s` intra-scene breath pauses and payoff emphasis (`s5–s6`), lower `s7` speed to `~1.00–1.05`, and regenerate `timeline.json`/`words.json` (`MC-001`, `MC-014`, `MC-015`).
3. **Fix monument typography CSS & sync `_studio/` (`runtime`, independent):** Enforce `font-variant-numeric: lining-nums tabular-nums` and `14–18 px` `.mcol` gap on `.st-monument-val` (`MC-004`), and run `studio.py upgrade` (`MC-025`).
4. **Fix portrait safe-area geometry (`platform-layout`, depends on #2):** Clear the `s1` ring bottom under `'Divide seventy-two'` (`MC-002`), inset `s5`/`s6` plot margins `14–18 px` inside portrait safe bounds, separate `'$2k'`/`'$1,000'`, and restore a top reference gridline (`$12k`/`$16k`) (`MC-018`).
5. **Fix visual collisions, match-cuts & alignment (`motion-graphics-designer`, depends on #2–#4):** Clear `39.27 s` header overlap (`MC-003`), preserve `s1->s2` and `s2->s3` continuity (`MC-006`, `MC-005`), separate `s4` `tag8`/`stamp` with longer `'whole years, no decimals'` dwell and `~0.45` dimmed opacity (`MC-019`, `MC-005`), align `HX=346 px` (`MC-016`), nudge `'YEAR'`/`24` labels (`MC-025`), and optionally stagger `'12% ×2 ×2 ×2 ×2'` (`MC-021`).
6. **Upgrade portrait staging & visual motion (`visual-director`, depends on #5):** Expand `s5`/`s6` plot span toward `y≈880 px`, animate `s5` setup (`26.5–29.5 s`, `MC-007`), add motivated push-ins on climax reveals (`MC-017`), visually split/stack coins, and resolve `s7`'s closing loop (`MC-020`, `MC-001`).
7. **Rebalance music bed & SFX (`audio-mix` / `real-sfx`, depends on #2, #5, #6):** Add `~3–4 dB` speech-reactive bed ducking and `250–800 Hz` warmth while softening the shaker (`MC-012`), thin `s3`/`s5` tick/chime storms and `-14 dBFS` `s6` peaks (`MC-013`), replace noise `scratch()`, align `s5` taps (`26.525–26.725 s`, `MC-021`), and keep one outro fade so sound cushions `s7` to `~51.8 s` (`MC-022`, `MC-001`).

## 7. Coverage and limitations

- **Target/version:** `projects/finance/rule-of-72/renders/portrait/final.mp4` (`720×1280` H.264 30 fps, `52.167 s` video / `48 kHz` mono AAC `52.150 s` audio); verified `current` against `renders/portrait/visuals.stamp.json` (`345ca6ee929b0a2ffa6bfbfcee04bca3b9b4ad3274236eff4bc07264dd4d5ebb`, 0 source input mismatches).
- **Specialist execution:** `parallel` — all three independent specialists completed with `high` confidence and passed schema + arithmetic verification.
- **Video:** Inspected `renders/portrait/final.mp4` across 150+ sampled timestamps covering all 7 scenes and 6 seams, full-res frames, frame-by-frame overlap sequences (`39.10–39.50 s`, `25.5–26.2 s`), Playwright `frame-review.py` (via `session-guard.py`), `motion-qa.json`, `seams.jpg`, `final-sheet.png`, and `qa/snap/*`. `V10` (character/anatomy) is `not_applicable` (weight 5 excluded; `applicable_weight = 95`).
- **Audio:** Direct multimodal listening (`final_mix_listened = true`) on extracted 24-bit PCM of `final.mp4` (`0.0–52.15 s` full pass + 8 targeted slices) and all 10 stems (`narration-full.wav`, `s1.wav..s7.wav`, `pause.wav`, `bed.wav`, `sfx-track.wav`), plus `ffprobe`, FFmpeg `ebur128`/`astats`/`silencedetect`, `.venv/bin/earshot measure`, Python cue/RMS checks, and 4 sync PNG frames. (Earshot reads `~3.0 LU` higher than FFmpeg `ebur128` on these mono tracks; FFmpeg `ebur128` matches the project QA target.)
- **Narration:** Delivered wording verified directly against `renders/portrait/final.mp4` via Whisper `small.en` and waveform cross-correlation (`r = 0.960–0.984` at zero lag) matching `src/narration.json`, `audio/words.json`, and `src/captions.js`; math/scope verified against `brief.json`, `storyboard.json`, `beatmap.json`, `qa/story-review.json`, `research/figures.py`, and `research/figures.md`.
- **Unresolved disagreements:** None (minor target-type metadata difference `studio_project` vs `rendered_video` logged as informational only; all three inspected the same current render).
- **Not assessed:** Landscape and square formats (portrait-only in `project.json`); physical playback on handheld mobile loudspeakers or calibrated studio monitors; external literature beyond `research/figures.py`/`figures.md` (`brief.research.required = false`).

## 8. Specialist artifacts

- **Video report:** [`video-review.json`](file:///Users/mahavir/Downloads/Repo/motion%20graphics/projects/finance/rule-of-72/qa/media-review/video-review.json)
- **Audio report:** [`audio-review.json`](file:///Users/mahavir/Downloads/Repo/motion%20graphics/projects/finance/rule-of-72/qa/media-review/audio-review.json)
- **Narration report:** [`narration-review.json`](file:///Users/mahavir/Downloads/Repo/motion%20graphics/projects/finance/rule-of-72/qa/media-review/narration-review.json)
- **Consolidated JSON:** [`media-review.json`](file:///Users/mahavir/Downloads/Repo/motion%20graphics/projects/finance/rule-of-72/qa/media-review/media-review.json)
