# Temp Execution Prompt (`2026-12-21`) — 8 GB Host Pre-Render Engineering Pass

> **Where to run:** Fresh session on this **8 GB Apple Silicon M2** (`apple-silicon-8gb`, `~1.8 GB` avail RAM, `~14.9 GB` free disk).  
> **Scope:** Complete **every non-16 GB engineering task** for `projects/fitness/series-gym-exercises/` (`35` initiated exercises + `1` gold-standard `romanian-deadlift`) so the **16 GB Mac** only has to run VoiceStudio `voxcpm2` narration, Whisper `words.json` alignment, `studio.py captions`, measured cue/BGM timing, contact-sheet visual review, final renders, `media-critic`, `fitness-qa`, and human sign-off.  
> **Delete when done?** This is a temporary execution prompt (`temp-prompt-21-12-2026.md`). After everything below passes and `HANDOFF-16GB.md` is updated, confirm with the owner before removing it.

---

## 0. Read First (Mandatory Context)

Before editing any file, read:
1. `projects/fitness/series-gym-exercises/SERIES-INSTRUCTIONS.md`
2. `projects/fitness/series-gym-exercises/RESEARCH-SUMMARY.md`
3. `projects/fitness/series-gym-exercises/HANDOFF-16GB.md`
4. `docs/motion-graphics-principles.md` (`MGL-001`–`MGL-013`) and `docs/motion-graphics-technical-reference.md` (`MGT-001`–`MGT-014`)
5. `.claude/skills/fitness-animation/SKILL.md` (3D exercise port checklist + traps!)
6. `.claude/skills/kit-release/SKILL.md` (`Studio.version` bump + catalogue + `upgrade --all` ritual)
7. Gold-standard visual & code reference: `projects/fitness/series-gym-exercises/romanian-deadlift/src/index.html`, `src/cues.js`, `audio/generate_bed_and_sfx.py`, `qa/final-contact-sheet.jpg`
8. Schemas: `specs/fitness-exercise-spec.json`, `specs/video-spec.json`
9. Check workspace status first: `git status -s` and `python3.12 scripts/studio.py doctor` (NOTE: `.gitignore`, `scripts/studio.py`, `src/pipeline/projects.py`, `tests/test-studio.py` already had uncommitted edits prior to this series — **do NOT revert or overwrite them**).

---

## 1. Hard Boundaries — What NOT to Run on This 8 GB Host

Leave ALL of these for the **16 GB Mac** (do **not** run them here, and **do NOT** fabricate their outputs):
- **VoiceStudio `voxcpm2` narration** (`mlx-community/VoxCPM2-8bit`, `profile_id="demo0001"`, `effect_preset="podcast"`, `allow_fallback: false` — hard 16 GB requirement per `specs/host-profiles.json`).
- **Whisper `small.en` `audio/words.json` alignment** and `studio.py captions <slug> --timing words` (depend on measured `voxcpm2` WAVs).
- **Running `audio/generate_bed_and_sfx.py`** to produce `audio/bgm.wav` / `audio/sfx-track.wav` (trim needs exact measured speech duration; **authoring** the script templates with placeholder cues/durations IS in scope!).
- **Batch HyperFrames `studio.py build` renders** for all 35 MP4s (saves `14.9 GB` free disk and avoids RAM thrashing; optional single sanity snapshot on 1 changed rig is okay only under `session-guard.py` and `--low-memory-mode < /dev/null`, never a full 35-clip render!).
- **`media-critic`**, **`fitness-qa` on final MP4s**, and **`qa/fitness-signoff.json`** (`MGL-010`: never fabricate human sign-offs or `verdict: "complete"` approvals without owner selection).

---

## 2. Exact Task List (Execute in Order)

### Task 1 — Clean Up Two Pre-Existing Series Quirks
1. **`projects/fitness/series-gym-exercises/romanian-deadlift/brief.json`**: Remove the **5 trailing commas** on lines **35, 48, 70, 77, and 89** (do not change any content).
   - Verify: `python3.12 scripts/studio.py series validate fitness/gym-exercises` exits `0` cleanly.
   - Verify: `python3.12 scripts/studio.py validate romanian-deadlift` reports no JSON decode error.
2. **`projects/fitness/series-gym-exercises/SERIES-INSTRUCTIONS.md` line 154**: Replace the stale `(gitignored per MGT-013)` parenthetical with `(tracked in git per current .gitignore and MGT-013)` to match the updated `MGT-013` and `.gitignore`.

*(Optional quick check with user if interactive: confirm HITL-2 hook selections from the 3 options inside each project's `qa/story-review.json` `hook.directions`, and whether `upbeat-loop` sounds clean. If running autonomously, leave `qa/story-review.json` `"verdict": "in-progress"` and keep `recommended_index` marked `"chosen": true` — never fake owner approval!)*

---

### Task 2 — Fix the Confirmed `barbell-bench-press` 3D Rig Bug
Already reproduced via `node scripts/rig3d-check.js barbell-bench-press` (`10.7 s`, exit 0, `FAIL`):
```text
FAIL: IK hand target 0.3 units beyond reach (limb fully stretched)
```
Everything else on `barbell-bench-press` passed cleanly (`gluteRest: -3.5`, `backRest: -1.98`, `headRest: -1`, `lumbarGap: 13.85`, `forearmSide: 2.48`, `wristBend: 4.21`, `barTilt: 0`, `handRollMismatch: 0`, `lockoutOverShoulder: 4.6`, `rackClearance: 32`, `gripToShoulder: 1.97`, `flareBottom: 45.09`, `chestGap: -0.36`).

- **Where:** `src/studio/kits/fitness/exercises3d.js`
  - `buildBenchBarbell` around **L2270–L2344** (`FA = 106, UA = 134, rT = Math.sqrt(UA*UA + FA*FA + 2*UA*FA*Math.cos(cfg.lockFlex * D2R))`).
  - Config at **L2409**: `{ touch: 85, lockFlex: 15, lockX: 6, plate: 90, rackBack: 70 }`.
- **Fix:** Inspect why reach falls `0.3` units short at lockout (either slightly increase `lockFlex` e.g. `15 -> 17` or `18`, or clamp `R` safely inside the actual solved rig reach across both male & female rigs), ensuring `forearmSide <= 12`, `lockoutOverShoulder <= 15`, `rackClearance >= 1`, and zero `hand`/`el` continuity spikes.
- **Verify (pure Node, no Chrome):**
  ```bash
  node --check src/studio/kits/fitness/exercises3d.js
  node scripts/rig3d-check.js barbell-bench-press
  node scripts/rig3d-check.js barbell-bench-press --gender f
  ```
  Both MUST pass cleanly with `0` failures.

---

### Task 3 — Add Missing `assets/fitness/data/exercises.json` Records
Check every exercise in `projects/fitness/series-gym-exercises/series.json` against `assets/fitness/data/exercises.json` (`specs/fitness-exercise-spec.json`). Currently **10 exercises are missing** from `assets/fitness/data/exercises.json`:
1. `incline-dumbbell-press`
2. `barbell-bent-over-row`
3. `face-pull`
4. `barbell-ez-bar-curl`
5. `hammer-curl`
6. `cable-triceps-pushdown`
7. `skull-crusher`
8. `goblet-squat`
9. `hanging-leg-raise`
10. `dead-bug` *(verify programmatically against `exercises.json` before editing!)*

Also check whether `bulgarian-split-squat` and `walking-lunge` should be added as dedicated records referencing their elevated/walking rigs (separate from flat `split-squat` and stationary `forward-lunge`).

**Strict rules (`fitness-animation` checklist & `tests/test-fitness.py`):**
- Only use valid muscle IDs from `assets/fitness/data/muscles.json` (plus `deep_not_drawn`).
- Pull verified Europe PMC citations (`sources[]`) straight from each project's `research/dossier.json` (zero fabricated URLs, zero `"40% 1RM"` percentages if `test-fitness.py` forbids percentage strings in exercise notes!).
- Set `rig3d_status: "pending"` temporarily until each rig is registered and passes `rig3d-check.js`, then remove `rig3d_status` and set `rig3d` + `engine: "3d"`.
- Verify `cue_checks`, `classification`, `variations`, `execution`, `joint_actions`, `tempo`, `breathing`, `errors`, `camera_angles`, `visual_requirements`, `progressions`, `difficulty`, `experience`, `evidence_grade`.

---

### Task 4 — Port 10 Existing `series-gym-101` Custom Stations + Adapt 2 + Build 5 New 3D Rigs in `exercises3d.js`

**Great news discovered in pre-research:** **10** of the non-ready exercises already have working 3D prototype pose math inside `projects/fitness/series-gym-101/*/src/index.html`! Only **5** need brand-new solvers from scratch, plus **2** small adaptations of existing `exercises3d.js` rigs.

*(Note: verify `dark` vs `light` material colors! `series-gym-101` used dark obsidian materials `#2A3248` — convert equipment props cleanly to `T3.colors.*` shared neutral steel/pad palette so they look crisp on off-white `#F6F3EC`!)*

#### Group 4A — Port working prototypes from `series-gym-101` into `src/studio/kits/fitness/exercises3d.js` (10 rigs)
| Exercise ID | Existing Prototype File & Line | Notes / Traps |
|---|---|---|
| `incline-dumbbell-press` | `series-gym-101/chest-training-guide/src/index.html` **L125** | Adapt `X3.press` (`L185`) onto `30°` bench incline; verify glute/upper-back/head contact on angled pads and straight forearm stack. |
| `dumbbell-chest-fly` | `series-gym-101/chest-training-guide/src/index.html` **L145** (`poseFly`) | Flat bench wide-arc hug with fixed soft elbow bend; avoid shoulder over-extension and plate/bench clipping. |
| `rear-delt-fly` | `series-gym-101/shoulder-training-guide/src/index.html` **L79–L106** | Already fixed V2 chest pad (`len=225, y=342, z=118, rot.x=-0.66`, male Tibi so no bra occludes scapulae!). |
| `barbell-ez-bar-curl` | `series-gym-101/biceps-curls-rated/src/index.html` **L168** (`poseEZ`) | Two-hand bar linked tightly to both fists; adapt `X3.curl` keeping elbows quiet. |
| `hammer-curl` | `series-gym-101/biceps-curls-rated/src/index.html` **L176** | Neutral handshake wrist orientation (`pr=0`); pair with `X3.curl`. |
| `incline-dumbbell-curl` | `series-gym-101/biceps-curls-rated/src/index.html` **L184** | Arms trail vertically behind torso on `45°–60°` incline bench; verify zero bench/arm clipping. |
| `overhead-triceps-extension` | `series-gym-101/triceps-training-ranked/src/index.html` **L131** | Both arms overhead, elbows hinged behind head; ensure hands/bar stay inside portrait `safe-top` (`>= y 128`). |
| `skull-crusher` | `series-gym-101/triceps-training-ranked/src/index.html` **L142** (`poseSkull`) | Back flat on bench (`y=232`), `90°` knees, flat floor feet; slight `~10–15°` backward upper-arm tilt! |
| `chest-dip` | `series-gym-101/triceps-training-ranked/src/index.html` **L155** (`poseDip`) | Parallel rails directly under palms (`x=±100, y=390`); add gentle forward torso lean for chest dip (distinct from upright triceps dip!). |
| `cable-triceps-pushdown` | `series-gym-101/triceps-training-ranked/src/index.html` **L174** | Tower `Z+205`, wheel `Z+97`, straight vertical cable straight to handle bar; elbows pinned beside ribs. |

#### Group 4B — Adapt 2 existing `exercises3d.js` rigs
| Exercise ID | Base Rig in `exercises3d.js` | Adaptation Needed |
|---|---|---|
| `bulgarian-split-squat` | `split-squat` + `split-squat-valgus` (`L1202–L1225`) | Add low rear bench prop under elevated trailing foot/laces; preserve knee-over-toes & hip-width stance checks + paired valgus fault rig! |
| `walking-lunge` | `forward-lunge` (`L1232–L1245`) | Chain smooth forward stepping translation on ground coordinate frame with soft hovering back knee above floor datum. |

#### Group 4C — Build 5 brand-new 3D rigs from scratch
| Exercise ID | Recommended Solver Reuse | Key Biomechanics / Checks |
|---|---|---|
| `barbell-bent-over-row` | Reuse `hingeSolver` / `buildHinge` (`RDL`, `L982`) with fixed `~45°` hip hinge | Torso angle locked quiet across rep (`<= 5°` bob); bar pulls vertically from mid-shin to lower ribs; elbows travel past ribs; optional paired `-bob` fault rig. |
| `face-pull` | Reuse standing shoulder-girdle frame (`L2436`) + high pulley cable tower (`Z` front at forehead height) | Rope splits smoothly past ears; hands finish *behind* elbows (external rotation check!); ribs stacked down. |
| `goblet-squat` | Reuse `X3.squat` (`L445`) holding vertical DB/KB cupped at sternum | Upright torso counterbalance; elbows track cleanly inside knees at bottom; heels flat. |
| `hanging-leg-raise` | Reuse `X3.pull-up` (`L2971`) overhead dead hang | Dead-still shoulders/torso hang; pelvis curls visibly upward past `90°` hip flexion (include bent-knee option or straight-leg!). |
| `dead-bug` | New supine floor-mat pose (like `X3.press` lying orientation at floor `y=47` without bench!) | Lower back sealed gently flat against mat; alternating opposite arm + leg extend smoothly without lumbar arch gap! |

**Critical `exercises3d.js` rules (`fitness-animation`):**
- **Every motion key MUST carry `fig.id` prefix (`p + key`)** — unprefixed keys freeze named figures!
- Every rig needs: `id`, `name`, `knowledge`, `period`, `phaseMap`, `rhythm`, `acts` (matching `exercises.json` muscle roles so `fitness.py check` passes!), `peaks`, `shots`, `camera`, `build`, and `checks`.
- Reuse valid bone names only (`'hips'`, never `'pelvis'`).
- Add at least one `checks` assertion per key coaching cue (`rig3d-check.js` runs them automatically!).
- Run **pure Node numeric QA** on every new/modified rig (**both genders**):
  ```bash
  node --check src/studio/kits/fitness/exercises3d.js
  node scripts/rig3d-check.js <new_or_fixed_ids...>
  node scripts/rig3d-check.js <new_or_fixed_ids...> --gender f
  ```
  (Note: the full 30+ rig suite takes ~7 min male / ~18 min female — run targeted batches first, then run full `rig3d-check.js` + `anatomy3d-check.js` once per `kit-release` ritual under `session-guard.py`!)

---

### Task 5 — Release the Updated Kit (`kit-release` Ritual)
Follow `.claude/skills/kit-release/SKILL.md` in exact order:
1. Update `assets/fitness/data/exercises.json` (`rig3d` set, `rig3d_status: "pending"` removed) and run:
   ```bash
   python3.12 scripts/fitness.py library
   python3.12 scripts/fitness.py check
   python3.12 scripts/fitness.py sculpt --check
   ```
2. Bump **`Studio.version`** in `src/studio/studio-core.js` (currently `'1.19.1'` -> `'1.20.0'`) with a concise changelog comment naming the bench-press reach fix + new 3D exercise rigs.
3. Update matching `version` and `last_verified` in:
   - `catalogue/data/shared/studio-runtime.json`
   - `catalogue/data/shared/fitness-kit.json`
4. Run tests & governance checks:
   ```bash
   python3.12 tests/test-fitness.py
   python3.12 tests/test-studio-runtime.py
   python3.12 scripts/motion-catalogue.py validate
   python3.12 scripts/workspace-governance.py
   ```
   *(And add bite tests in `tests/test-rig3d.py` for the newly ported/fixed rigs if feasible; run under `session-guard.py` if slow.)*
5. Sync runtime into **all projects** (including all 35 new ones — `src/_studio/` is only `~2.5 MB` each = `~87 MB` total):
   ```bash
   python3.12 scripts/studio.py upgrade --all
   ```
   *(Note: verify `session-guard.py status` first; remember `upgrade --all` never edits `src/_studio/` manually — it syncs cleanly from `src/studio/` and archives any stale renders on other projects into `renders/history/`.)*

---

### Task 6 — Pre-Author `src/index.html`, `src/cues.js` & `audio/generate_bed_and_sfx.py` Scaffolds (All 35 Projects!)
Model every single composition closely on the gold standard **`projects/fitness/series-gym-exercises/romanian-deadlift/`**, using **each project's own `fitness.json` & `storyboard.json`** (do NOT copy RDL's text or duplicate RDL's exact opening camera/MG!).

For each of the 35 projects:
1. **`src/cues.js`** (placeholder, clearly marked `// PROVISIONAL — re-generate from measured VoxCPM2 audio/timeline.json & audio/words.json on 16 GB host!`):
   - Populate `duration`, `s1..s6` from `storyboard.json`, and symbolic `w.*` cue timestamps matching `storyboard.json` beats so `src/index.html` loads and parses cleanly without errors!
2. **`src/index.html`** (pure off-white `#F6F3EC`, sharp minimal `sinew-lab`, portrait `720×1280 @ 30 fps`):
   - Exact `#studio-format` block + `_studio/` script includes matching `romanian-deadlift/src/index.html`.
   - Radial hairline floor grid (`rgba(27,29,41,0.14)`) + `#C2381F` architectural datum line + soft blob shadow.
   - Single continuous 3D Tibi (`T3.scene(stage, <rig3d>, ...)`) with **word-driven rep choreography** (`m.paths = []` -> authored smooth reps starting **mid-rep on frame 0**!).
   - Unique **`opening_camera`** and **`opening_motion_graphic`** from `fitness.json` / `storyboard.json` (0 adjacent repeats across the series!).
   - Bare `Outfit 300` `46 px` title wipe (`opacity: 0.9` at frame 0) + `#C2381F` hairline rule underneath.
   - **Zero boxes, zero outlines, zero fills, zero pills, zero formal slide notations (`MGL-012`)**.
   - **Plain-language bare pins (`MGL-013`, `FX.pin(..., { bare: true })`)** anchored to valid rig bones/muscles (`'hips'`, never `'pelvis'`), pushed out into clear off-white paper.
   - **`s5` mistake-vs-fix contrast:** paired fault rig where available (or secondary pose solver like RDL's `solveRound`), dashed `#C2381F` error curve -> solid `#0F766E` fix line.
   - **`s6` closing scene:** wide pullback with **continuous linear slow orbit** (`'none'` easing, zero freezes `>= 2 s`), bare 3-cue list -> unboxed `Sinew •` + `"See what your body is doing."` + `"General education, not medical advice."`
   - **Effort color ramps `>= 0.55 s`** (zero popping).
   - **Captions:** `Studio.comp.captions(root, window.STUDIO_CAPTIONS || []).schedule(tl)` using `sharp-thin` preset (`#4A4E60` base, `#C2381F` spoken highlight), honoring each project's `caption_lane` (`upper` for `push-up`, `skull-crusher`, `standing-calf-raise`, `seated-calf-raise`, `forearm-plank`, `dead-bug`).
   - Also check **no HyperFrames-banned patterns** (`@keyframes`, `ScrollTrigger`, `vh`/`vw`, CDN `<script>`, `requestAnimationFrame`, `setInterval`/`setTimeout`, `Math.random()`).
3. **`audio/generate_bed_and_sfx.py`** (template ready for 16 GB post-TTS run!):
   - Modeled directly on `romanian-deadlift/audio/generate_bed_and_sfx.py` (`ROOT = HERE.parents[4]`, `mood='playful'`, `bgm_track='upbeat-loop'`, `bed_under_voice_db=22.0`, `sfx_peak=0.16`, `fade_out=1.6`, zero whooshes, symbolic event anchors tagged `# TODO: snap to measured audio/words.json on 16 GB host`).
4. Update `fitness.json` in each project to reflect the newly verified `rig3d` id and `"rig3d_status": "ready"`.

*(Optional light sanity check on 1–2 compositions only if RAM allows: `hyperframes lint projects/fitness/series-gym-exercises/<slug>/src` — pure static lint, zero rendering!)*

---

### Task 7 — Update Validation, `HANDOFF-16GB.md` & `RESEARCH-SUMMARY.md`
1. Run final sweeps across ALL 36 projects:
   ```bash
   python3.12 scripts/studio.py series validate fitness/gym-exercises
   python3.12 scripts/studio.py validate <slug>   # loop all 35 + romanian-deadlift
   python3.12 scripts/studio.py script <slug>     # optional spot-check / sweep
   python3.12 scripts/studio.py direction <slug>  # verify no unexpected issues
   python3.12 scripts/fitness.py check
   python3.12 scripts/workspace-governance.py
   ```
2. Check `git status -s` (ensure no stray temp/scratch files inside repo).
3. Update **`projects/fitness/series-gym-exercises/RESEARCH-SUMMARY.md`** rig status table (all 36 rigs now `ready` or exact honest remaining gaps!) and update **`projects/fitness/series-gym-exercises/HANDOFF-16GB.md`** so the 16 GB session starts directly at **VoiceStudio `voxcpm2` narration -> Whisper `words.json` -> `studio.py captions` -> snap `src/cues.js` & `generate_bed_and_sfx.py` -> visual `frame-review.py` -> `studio.py build` -> `fitness-qa`/`media-critic` -> human listen & `G1`/`G3` sign-off!**

---

## 3. Copy-Paste Kickoff Message for the Fresh 8 GB Session

```text
Execute projects/fitness/series-gym-exercises/temp-prompt-21-12-2026.md end-to-end on this 8 GB Apple Silicon Mac.

Stay strictly within its §1 boundaries: do NOT run VoiceStudio voxcpm2, Whisper alignment, studio.py captions, BGM synthesis, or batch 35-video renders here — leave those for the 16 GB Mac. Complete Tasks 1–7 in order (fix romanian-deadlift/brief.json + SERIES-INSTRUCTIONS.md, fix barbell-bench-press 0.3-unit reach bug in exercises3d.js, add missing exercises.json records, port the 10 gym-101 custom stations + adapt 2 + build 5 new 3D rigs verified by pure-Node rig3d-check.js for both genders, run kit-release bump + studio.py upgrade --all, author provisional src/cues.js + src/index.html + audio/generate_bed_and_sfx.py templates for all 35 projects modeled on romanian-deadlift, validate everything, and update RESEARCH-SUMMARY.md + HANDOFF-16GB.md).

Report exact Node rig3d-check results, Studio.version bumped, validator counts, and any remaining rig/visual checks honestly (never fabricate pass results or human sign-offs).
```
