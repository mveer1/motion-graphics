# Windows plan — `series-gym-exercises` (fitness / Sinew)

> **What this is:** the single plan for work done on the Windows laptop, and what is handed to the Macs.
> **Status (2026-12-22):** Phase A done (`series-gym-exercises/CRAFT-PLAYBOOK.md`). Phase B: `leg-press` and `barbell-ez-bar-curl` rewritten and waiting for owner review (`<project>/qa/owner-review.md`). Nothing committed.
> **Written:** 2026-12-22. Supersedes the earlier draft `series-gym-exercises/prompt-01-*` (removed).
> **Series:** `projects/fitness/series-gym-exercises/` (36 films, 30–50 s portrait). Canonical style: `SERIES-INSTRUCTIONS.md`. Gold standard: `romanian-deadlift/`.

---

## 1. Direction (owner, 2026-12-22)

- The goal is that people **stop, watch, listen and come back**. Fun, simple, elegant and stylish beats information-dense.
- Science is a **guardrail**: everything said is true and safe, but no film becomes a research paper.
- Research effort goes into **craft**:
  - **visuals** that are exceptional within the series style;
  - **narration** that is engaging, simple and elegant;
  - **how the two are merged** into one experience.
  - All three are grounded in what engages people on **Instagram and YouTube**.
- On owner request, the laptop **rewrites a project entirely**: story, narration and visuals.
- **Not this laptop's call:** voice and voice model.
- **This laptop does write:** the narration text, pronunciations, pauses and emphasis.

---

## 2. Who does what

| Work | Windows laptop | 16 GB Mac | 8 GB Mac | Owner |
|---|---|---|---|---|
| Craft research → `CRAFT-PLAYBOOK.md` | ✅ | | | reviews |
| Light accuracy check of what is said and shown | ✅ | | | G1 sign-off later |
| Full project rewrite: story, hooks, narration, visuals | ✅ | | | picks hooks, approves |
| Pronunciations, pauses, emphasis in the narration | ✅ | | | |
| Voice and voice model, overall speech rate | ❌ | ✅ decides | | decides |
| Preview contact sheets on estimated timing | ✅ | | | looks |
| Voice synthesis, word timings, captions | ❌ | ✅ | | |
| Snapping visual beats to real word times; music and sound effects | ❌ | ✅ | | |
| Final contact sheets, render, QA, critic | ❌ | ✅ | optional overflow | |
| Listen and G1/G3 sign-off | ❌ | | | ✅ |

### Why the laptop can't do the voice-side work
- Voice synthesis needs Apple Silicon (VoxCPM2 runs on MLX).
- `whisper-cli` is not installed here.
- Final renders belong on the Mac render host.
- `studio.py doctor` misreports this laptop as `apple-silicon-16gb`, so nothing here relies on host-profile behaviour.

---

## 3. Phase A — Craft research (once, before any project)

### 3.1 Questions the research must answer

| Area | Questions |
|---|---|
| **Platform engagement** (Instagram Reels, YouTube Shorts) | What do the platforms say drives viewing and recommendation (watch-through, rewatch, shares, saves, "swiped away")? What gets penalised (watermarks, reposted content, low-effort loops)? Sound-on vs sound-off viewing and what captions must do. What makes a short worth sharing or saving for a gym-goer. |
| **Hooks** | What stops the scroll in the first 1–3 s, picture and words together. Which hook types fit a single-exercise film (a mistake you're making, a surprising feel, a quick self-test, a bold-but-true claim). How to avoid clickbait that breaks trust. |
| **Narration** | Writing for the ear: short sentences, one idea per film, second person, concrete verbs, rhythm, where to pause, how to land a line. How great coaches cue a lift in a few words. What makes voice-over feel human rather than read-out. |
| **Visuals** | What makes motion graphics look premium and stylish on a light canvas: restraint, type scale and contrast, camera energy, easing, rhythm of change, colour discipline, negative space. How the series' opening camera and opening motion-graphic catalogue (`SERIES-INSTRUCTIONS.md` §3) can be used at its best. |
| **Merging picture and words** | How narration and visuals should divide the work: show it while saying it; don't put the spoken words on screen as extra text; one focal point at a time; the picture leads the word slightly. How long a beat must hold to register. How the mistake-vs-fix and the ending should feel. |

### 3.2 Sources, in this order
1. **What the repo already knows. Read first; it is the cheapest and already measured:**
   - `docs/reference-playbook.md` (64 measured reference videos)
   - `docs/personality-and-hooks.md`, `specs/hook-formulas.json`
   - `docs/shot-grammar.md`, `docs/explanation-devices.md`
   - `docs/short-form-lessons.md`, `docs/social-media-skills-lessons.md`
   - `.claude/skills/short-form/SKILL.md`, `.claude/skills/story-writer/references/lessons.md`
   - `.claude/skills/fitness/references/storytelling.md`, `foreign-reference-videos-study.md`
   - `.claude/skills/motion-design/`, `.claude/skills/kinetic-typography/`
   - `docs/motion-graphics-principles.md`, `docs/caption-design.md`
2. **Official platform guidance:**
   - YouTube Help and YouTube Creators (Shorts, analytics definitions);
   - Instagram / Meta for Creators and the Instagram blog (Reels tips, ranking explained, recommendation guidelines).
3. **Established writing-for-the-ear guidance:** BBC Academy, NPR Training, plainlanguage.gov.
4. **Multimedia-learning research:** Mayer's principles (signalling, redundancy, temporal contiguity, coherence, segmenting), via peer-reviewed sources (Europe PMC / publisher pages).
5. **Reputable motion-design writing:**
   - School of Motion, Motionographer;
   - platform motion guidelines (Material Design motion, Apple Human Interface Guidelines motion).

### 3.3 Source rules
- **Never used:** unknown blogs, forums, content farms, link shorteners, growth-hack sellers, or any site that asks to install something.
- **No downloads:** no downloading or scraping of other creators' videos. If the owner wants specific reference videos studied, they supply them and `reference-analyst` handles them.
- **Techniques only:** learn techniques, never copy assets or sequences (`ARCHITECTURE.md` §0.8).
- **Platform claims carry their source:** every platform "fact" in the playbook cites where it came from. Anything unofficial is marked as a heuristic, not fact.

### 3.4 Output
`projects/fitness/series-gym-exercises/CRAFT-PLAYBOOK.md`: short, practical, written as rules plus good and bad examples.

1. **Series recipe:** the 6-beat blueprint from `SERIES-INSTRUCTIONS.md` §4, made concrete. For each beat: what the picture does, what the voice says, word budget, and where the pause goes.
2. **Hook kit:** 4–5 hook types with a fill-in pattern, picture plus line, and a "too clickbaity" test.
3. **Narration rules:** a word list to avoid (lecture words, hedges, jargon per `MGL-013`), sentence-length limits, how to land the takeaway, and pause and emphasis conventions (§4.3).
4. **Visual rules:** what "exceptional" means in this series, per beat, within `SERIES-INSTRUCTIONS.md`. Camera and motion-graphic pairings by lift type. What never to do.
5. **Merge rules:** say-show timing, one focal point, no on-screen text repeating the words, and how captions and labels share the frame.
6. **Self-review checklist** run on every rewritten project before it goes to the owner.
7. **Gold-standard calibration:** `romanian-deadlift` scored against the checklist. What already works and what the series should do better.

If the playbook conflicts with `SERIES-INSTRUCTIONS.md`, list the proposed change for the owner. Do not edit the instructions unasked; another session also edits them.

**Gate A:** the owner reviews the playbook before any project rewrite starts.

---

## 4. Phase B — Full project rewrite (only projects the owner names)

### 4.1 Before touching a project
- `git status -- <project folder>` and `python scripts\session-guard.py status`.
- If another session has uncommitted edits in that project, stop and ask the owner.
- Work on top of the latest runtime: currently `1.20.1`, upgraded by another session on 2026-12-22.

### 4.2 Steps per project
1. **Light accuracy check.** Every line that will be said or shown must be true and safe, with 1–3 good sources.
   - Cut numbers unless they make the film better.
   - Replace hype ("ten times easier", "half the burn", "way faster"...).
   - Edit `research/dossier.json`, `research.json` and `research.md` only where a claim is wrong, missing or no longer used.
   - Sources: Europe PMC, PubMed or journal pages only.
2. **Story.**
   - **Hooks:** 3 genuinely different hook directions (picture + line + why it works), drawn from the playbook's hook kit.
   - **Beats and scene plan:** `beatmap.json` and `storyboard.json` (`why`, `shot`, `device`, `caption_lane`, planned visual beats per scene).
   - **Review file:** `qa/story-review.json`. The recommended hook is marked as a suggestion only, and the verdict stays `in-progress`.
3. **Narration.** Write `src/narration.json`; see §4.3.
4. **Visuals.** Rewrite `src/index.html` against the playbook and `SERIES-INSTRUCTIONS.md`:
   - opening camera move + opening motion graphic;
   - target and setup with the working muscles visible;
   - execution with the one key path, angle or tempo graphic;
   - mistake-vs-fix;
   - a live, non-frozen ending (`MGL-004`, `MGL-006`, `MGL-012`).
   - Also: `src/cues.js` beats hang off named word anchors (`w.*`), marked `PROVISIONAL`; `fitness.json` gets the opening choices and fault rig; `python scripts\studio.py formats <slug>` regenerates the format file.
5. **Sound-effect plan.** Update the event list in `audio/generate_bed_and_sfx.py` to the new visual moments, using the same symbolic anchors. Do not run it.
6. **Checks (laptop):**
   ```powershell
   python scripts\validate-research.py projects\fitness\series-gym-exercises\<slug>
   python scripts\fitness.py dossier <slug>
   python scripts\fitness.py check
   python scripts\studio.py validate <slug>
   python scripts\studio.py script <slug>
   python scripts\studio.py direction <slug>
   python scripts\studio.py hook score "<hook 1>" "<hook 2>" "<hook 3>"
   hyperframes lint projects\fitness\series-gym-exercises\<slug>\src
   python scripts\frame-review.py <slug> --fonts google
   ```
   - Look at every contact sheet (`MGL-007`).
   - The first project proves `frame-review.py` works on Windows. If it doesn't, previews move to the Mac list and the owner is told.
   - If a 3D rig choreography changes, also run `node scripts\rig3d-check.js <rig>` and `node scripts\rig3d-check.js <rig> --gender f`.
7. **Self-review.** Run the playbook checklist (§3.4 item 6) and record the result.
8. **Owner review package.**
   - The 3 hooks;
   - the script as it will be heard (with pauses);
   - the contact sheets;
   - the checklist result;
   - the files changed.
   - The owner picks the hook and approves or asks for changes.
9. **Hand off.** After owner approval, add the project to a **"Ready for voice (from Windows)"** list in `HANDOFF-16GB.md`. Edit only that section, with the date and any notes. The owner commits and pushes; the agent never commits.

### 4.3 Narration: what the laptop writes, and what it leaves alone

**Writes:**
- **`text`:** the words as they appear in captions (real spelling).
- **`tts_text`:** the same words plus speech markup supported by VoiceStudio `POST /generate`:
  - pauses: `[pause 300ms]`;
  - slower delivery: `[slow]…[/slow]`;
  - stress: `[emphasis]…[/emphasis]`;
  - spelled letters: `[spell]…[/spell]`;
  - pronunciations: `[[word|say-as]]`, for example `[[RDL|R-D-L]]`, `[[EZ-bar|E-Z bar]]`.
  - Kokoro-only IPA links (`[Word](/ipa/)`) are avoided so the text stays voice-model neutral.
- **Per-scene `speed`:** relative pace intent only, for example slower on the first cue and the mistake, slightly faster on the recap (`MGL-003`). The Mac may rescale it for the chosen voice.
- **`research.json` `acoustic_guidance.phonetic_lexicon`:** pronunciations used across the film.

**Does not touch:**
- `project.json` voice and audio settings;
- `voice_preset`, voice, model, profile;
- overall speech rate;
- `acoustic_guidance.recommended_voice` / `speech_rate`.

Two flags for the Mac:
- **Scene gap:** the gap between scenes (`acoustic_guidance.inter_scene_pause_sec`, currently `0.26 s`, used by `build-audio.py` as its default) is left as is. Repo-wide docs say 0.5 s, so the owner or the 16 GB Mac should settle it.
- **Markup support:** if the chosen voice model ignores any markup, the 16 GB Mac strips it or falls back to punctuation pauses.

### 4.4 What a project rewrite never touches
- `src/_studio/` (synced runtime copy).
- `src/studio/` (shared runtime). If a film needs a runtime change, propose it to the owner first; it affects every project (`kit-release`).
- `audio/` outputs, `renders/`, `out/`, `series.json` status, `qa/fitness-signoff.json`.
- Story verdict `complete`, or any human approval (`MGL-010`).

---

## 5. Handed to the 16 GB Mac (per "ready for voice" project)

1. **Voice and settings:** choose and lock the voice and model (owner / `voice-director`), then `build-audio.py`, then check `audio/timeline.json`.
2. **Markup check:** confirm the `[pause]`, `[slow]`, `[emphasis]` and `[[...]]` markup was honoured; listen to the hook and the mistake line.
3. **Word timings:** Whisper → `audio/words.json`, checked against `text` (`MGT-003`).
4. **Captions:** `studio.py captions <slug> --timing words`.
5. **Snap timing:** snap the `w.*` anchors in `src/cues.js` and the events in `audio/generate_bed_and_sfx.py` to the real word times. Never run `beatmap.py storyboard --force` (`MGT-005`).
6. **Music and sound effects:** run `generate_bed_and_sfx.py` (bed 24–28 LU below speech, `MGL-011`).
7. **Contact sheets with real timing:** `frame-review.py`, and look at every sheet.
8. **Render:** `studio.py build <slug>`.
9. **QA:** `fitness-qa.py`, `fitness-gates.py`, `media-critic`.
10. **Owner:** listen, G1/G3 sign-off.

Rules for what comes back:
- A visual or script problem found on the Mac goes **back to the laptop** (the owning phase).
- Only pure timing nudges are fixed on the Mac.

## 6. 8 GB Mac
- **Required:** nothing.
- **Optional:** render overflow (steps 7–9 above) for projects the 16 GB Mac has already voiced and timed; check free disk first. It does not produce narration.

## 7. Owner
1. Review this plan.
2. Review `CRAFT-PLAYBOOK.md` (Gate A).
3. Name the projects to rewrite.
4. Pick hooks and approve each project's package.
5. Commit and push.
6. Choose the voice.
7. Final listen and G1/G3 sign-off.

---

## 8. Projects (36)

All start as **waiting for owner request**. `romanian-deadlift` is the reference; rewrite it only if asked.

| Group | Projects |
|---|---|
| Chest | `barbell-bench-press`, `incline-dumbbell-press`, `dumbbell-chest-fly`, `push-up`, `chest-dip` |
| Back | `pull-up`, `lat-pulldown`, `barbell-bent-over-row`, `seated-cable-row`, `one-arm-dumbbell-row`, `face-pull` |
| Shoulders | `overhead-press`, `dumbbell-lateral-raise`, `rear-delt-fly` |
| Biceps | `standing-dumbbell-curl`, `barbell-ez-bar-curl`, `incline-dumbbell-curl`, `hammer-curl` |
| Triceps | `cable-triceps-pushdown`, `overhead-triceps-extension`, `skull-crusher` |
| Quads & glutes | `barbell-back-squat`, `goblet-squat`, `leg-press`, `bulgarian-split-squat`, `walking-lunge`, `leg-extension` |
| Posterior chain | `conventional-deadlift`, `romanian-deadlift` (reference), `barbell-hip-thrust`, `seated-leg-curl` |
| Calves | `standing-calf-raise`, `seated-calf-raise` |
| Core | `forearm-plank`, `hanging-leg-raise`, `dead-bug` |

Known watch-outs from the 2026-12-22 audit, to clear during each rewrite:
- **Current hooks with hype numbers:**
  - `goblet-squat` ("ten times easier"), `skull-crusher` ("half the burn");
  - `overhead-triceps-extension` ("1.4×"), `seated-leg-curl` ("over fifty percent");
  - `walking-lunge` ("way more"), `leg-extension` ("way faster").
- **Thin research:** `seated-calf-raise` has only 2 sources.
- **Reference project:** `romanian-deadlift` has no research files and 7 known `studio.py validate` errors (rewrite only if asked).
- **3D rigs:** 17 rigs are new, ported or fixed and have only numeric checks so far. Their visual check happens in the project's contact sheets.
