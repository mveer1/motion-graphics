# Prompt 03 — Initiate `GA-11` to `GA-15` (Deep Research, Story, Hooks, Scaffolds — 8 GB Pass)

> **Prerequisites:** `GA-01`–`GA-10` are **ALREADY completed and validated** (`prompt-01` + `prompt-02`, `RESEARCH-SUMMARY.md`, `HANDOFF-16GB.md`). **Do NOT re-create or touch `GA-01`–`GA-10` (including `GA-10` `sixty-second-rest-intervals`) or the 4 legacy folders** (`hip-thrust-vs-squat`, `knees-past-toes`, `standing-vs-seated-calf`, `upper-body-workout`).  
> **Run before:** `prompt-04-ga16-ga20-preprod.md`. Split into two 5-film prompts deliberately so depth, script craft, and validation quality never drop.  
> **Host:** 8 GB Apple Silicon M2 (`apple-silicon-8gb`).  
> **Source backlog:** `docs/project-idea-candidates.md` lines `244–345` + editorial caveats line `3619`.  
> **Series standard:** `projects/fitness/series-gym-advanced/SERIES-INSTRUCTIONS.md` (portrait `720×1280 @ 30 fps`, **`30 s – 3 min`**, cool alabaster-slate `#F2F5F8`, Electric Teal `#00756D` AA accent, Signal Orange `#C2410C` warning only, `sharp-teal` bare captions, `Studio.version` `1.20.1`, restrained `#E5EBF2`/`#CDD6E2` light gym props, detailed 3D Tibi, `pinecone-ambient` CC0 BGM).

---

## 0. Hard Boundaries — What Stays for the 16 GB Mac (DO NOT Run Here)
- **VoiceStudio `voxcpm2` narration synthesis** (`mlx-community/VoxCPM2-8bit`, `demo0001`, `podcast`, `allow_fallback: false` — hard 16 GB host requirement).
- **Whisper `small.en` `audio/words.json` alignment** and `studio.py captions <slug> --timing words`.
- **Running `audio/generate_bed_and_sfx.py`** to write `audio/bgm.wav` / `audio/sfx-track.wav` (author template scripts only with symbolic placeholders; mix after `voxcpm2` measures exact duration on 16 GB!).
- **Batch final HyperFrames MP4 renders** (`studio.py build`), **`media-critic`**, **`fitness-qa` on final MP4s**, and **`qa/fitness-signoff.json`**.
- **Never fabricate owner approvals** (`HITL-2` hook selection or `HITL-3` sign-off -> keep `qa/story-review.json` `"verdict": "in-progress"` with the recommended option marked `"chosen": true`).
- **Repo hygiene:** Keep all scratch scripts/JSON outside the repo (under your conversation artifact `scratch/` dir). Do NOT revert pre-existing uncommitted changes or run `studio.py upgrade --all`.

---

## 1. Exact Scope: `GA-11` Through `GA-15` (Fitted to `30 s – 3 min` Portrait)

`GA-11` was originally sketched as `long` (6–7 min) in `docs/project-idea-candidates.md`. Per the **`30 s – 3 min` rule** and **`MGL-009` complexity budgets** (`short`: 1 mechanism, `<= 3` new terms; `mid`: 1 mechanism + 1 worked case OR 2 linked mechanisms, `<= 6` new terms), scope `GA-11` tightly to **time-efficiency vs fatigue/tracking catch on isolation/machine lifts vs heavy compounds** (one tight honesty tag on cluster sets — do NOT try to teach cluster-set programming!).

Opening moves and MG devices continue cleanly from **`GA-10`** (`Wide dolly pull-back` + `ATP/PCr battery recharge gauge`) with **zero adjacent repeats**:

| ID | Slug | Title | Form & Target Dur (Scenes) | Opening Camera Move | Opening MG Device | Core Mechanism / Scope (`MGL-009`) | Verified 3D Rigs (`rig3d-check.js`) & Flagged Gaps |
|---|---|---|---|---|---|---|---|
| `GA-11` | `intensity-techniques-time-trade` | Drop Sets, Myo-Reps, Rest-Pause: Real Shortcuts—With One Catch | **`mid`** `160–170 s` (`11`) | **Lateral whip-track** (gliding past 3 stations) | **Four-lane clock-time race strip** (straight sets vs drop set vs rest-pause vs myo-reps) | Effort-matched hypertrophy in `~30–67%` less time vs acute fatigue/tracking catch; isolations/machines vs heavy compounds (brief tag: cluster sets = power/velocity, not pump!) | Verified: `leg-extension`, `curl`, `raise`, `squat-rack`. **No rig gap.** |
| `GA-12` | `long-femurs-squat-lean` | Why Tall Lifters Lean Forward in the Squat (And Why Coaching "Chest Up!" Breaks It) | **`mid`** `155–165 s` (`11`) | **Side-profile crane pan** (plumb line floor → bar) | **Dual segment-ratio skeleton overlay** + mid-foot plumb line | Center-of-mass triangle geometry: long femurs force forward lean to keep bar over mid-foot; levers = stance/toe flare, high- vs low-bar, heels; anatomy vs "squat morning" check | Verified: `squat`, `squat-rack`, `squat-blocked`, `goblet-squat`, `bulgarian-split-squat`. **GAP:** No femur/torso morph slider in `exercises3d.js` → custom 2D geometric segment-ratio SVG side-by-side (`illustrative`!). |
| `GA-13` | `flat-shoes-vs-lifting-heels` | What a 2 cm Heel Actually Changes Inside Your Squat | **`short`** `50–58 s` (`6`) | **Floor-level macro push-in** (heel → ankle → torso) | **Animated 2 cm wedge + trading knee/hip torque arrows** | Artificial ankle dorsiflexion buys upright torso, smaller hip moment arm, bigger knee/quad demand; deadlift flips the trade (extra ROM!). Links to legacy `knees-past-toes`. | Verified: `squat`, `deadlift`. (`T3.heelLift` exists for calves, NOT as a squat wedge prop.) **GAP:** No 3D heel-wedge mesh → custom SVG/Three.js wedge slab under heels + dynamic tibia angle overlay! |
| `GA-14` | `belt-valsalva-mechanics` | Stop Squeezing Your Lifting Belt Tighter—Push Out Into It | **`short`** `50–58 s` (`6`) | **Tight orbital dive to torso** | **360° pressurized cylinder / soda-can cutaway** | Belt + inhalation raises trunk rigidity via **mechanical belt moment + IAP** (core stays active, does NOT turn weak!). Coaching cue (`~1–2 fingers`) + **mandatory BP/Valsalva safety note**. | Verified: `squat-rack`, `deadlift`. **GAP:** No 3D belt mesh or torso cross-section → custom unboxed 2D cylinder SVG cutaway (`illustrative`!). |
| `GA-15` | `bench-press-sticking-points` | Why Your Bench Press Always Dies in the Exact Same Spot | **`mid`** `160–170 s` (`11`) | **Low-angle J-path track** (side view following bar) | **Live bar J-path + velocity-dip curve** (dual shoulder/elbow torque bars) | Force-reduced transition after rebound fades (`~0.2 s` onset, `~0.9 s` duration); sticking spot ≠ always weakest joint directly at stall; 3 zones → targeted fixes (paused/wider, bar-path/Spoto, close-grip/triceps). | Verified: `barbell-bench-press` (`1.20.0` lockout fix ok!), `cable-triceps-pushdown`, `incline-dumbbell-press`. **GAP:** Spoto/board/grip-width variants lack separate `rig3d` presets → custom bar J-path & velocity-dip SVG overlays! |

---

## 2. Verified Research Seed Pack (Re-verify Verbatim on Europe PMC Before Writing Dossiers!)

All PMIDs below were already fetched and read verbatim from **Europe PMC (`resultType=core`)** on **2026-12-21** (`0` retractions, `0` preprints among `SRC:MED` hits). Re-confirm exact fields and full abstracts when populating `research.json`, `research.md`, and `research/dossier.json`:

### `GA-11` — Drop Sets, Myo-Reps, Rest-Pause
- **`PMID:42112925`** · `DOI:10.1519/jsc.0000000000005388` · **Bradshaw et al. 2026**, *JSCR* 40(6):638–649 — **Direct Myo-reps RCT!** Acute crossover (`n=9`) + 8-wk RCT (`n=22` resistance-trained men) on flat bench, incline bench, seated cable fly (2×/wk). Lower session duration (`p<0.001`), **`~30%` less volume load** (`p=0.001`), NO between-group diffs in EMG (`p=0.374`), mean barbell velocity (`p=0.766`), muscle size, or strength. *(Key update: we DO have a 2026 trained-lifter myo-reps RCT now — still small `n=22`, upper-body only, 8 wk!)*
- **`PMID:41920484`** · `DOI:10.1186/s40798-026-01012-1` · **Havers et al. 2026**, *Sports Med Open* 12(1):38 — **SR/MA**, 12 studies (`n=274`): drop sets raised acute RPE (`SMD=1.62`, `[0.33, 2.91]`) and lactate (`SMD=0.67`, `[0.20, 1.14]`); NO chronic diff in hypertrophy (`SMD=0.04`), strength (`SMD=-0.04`), or endurance (`SMD=0.53`).
- **`PMID:37523092`** · `DOI:10.1186/s40798-023-00620-5` · **Sødal et al. 2023**, *Sports Med Open* 9(1):66 — **SR/MA**, 6 studies (`n=142`, 28W/114M; 5 in MA): drop sets matched traditional hypertrophy; some took half to one-third the time.
- **`PMID:34260860`** · `DOI:10.1139/apnm-2021-0278` · **Enes et al. 2021**, *APNM* 46(11):1417–1424 — 8-wk RCT, `n=28` trained men (RP `10`, DS `9`, TRT `9`, volume-equalized): similar thigh MT; RP slightly higher back-squat 1RM (`p=0.001`).
- **`PMID:28617715`** · `DOI:10.1519/jsc.0000000000001923` · **Prestes et al. 2019**, *JSCR* 33(7S):S113–S121 — 6-wk RCT, `n=18` trained (9 RP, 9 TRAD): similar 1RM; RP greater thigh thickness (`11±14%` vs `1±7%`) & LP endurance (`27±8%` vs `8±2%`) — small `n`, wide SD.
- **`PMID:42340141`** · `DOI:10.1111/sms.70327` · **Vargas-Molina et al. 2026**, *SJMSS* 36(7):e70327 — 8-wk RCT, `n=23` (20M/3W), PO-RP vs PO-DS: comparable DXA lean mass (`+1.2` vs `+1.4 kg`, `p=0.688`) & bench 1RM (`+9.5` vs `+12.3 kg`, `p=0.086`).
- **`PMID:39534528`** · `DOI:10.3389/fspor.2024.1467762` · **Almeida et al. 2024**, *Front Sports Act Living* 6:1467762 — acute crossover `n=15` trained men: RP higher RPE (`8.5` vs `6.0`) & discomfort (`8.0` vs `5.0`); negative affect (`0` to `-5`) in 40% of RP lifters!
- **`PMID:28130627`** · **Angleri et al. 2017** (within-subject `n=32`, 12 wk, volume-equalized: CSA `+7.6%` TRAD / `+7.8%` DS); **`PMID:28474868`** · **Fink et al. 2018** (`n=16`, 6 wk, 1 DS vs 3 NS, small `n`).
- **`PMID:34125411`** · **Iversen et al. 2021**, *Sports Med* (narrative review, roughly halves workout time); **`PMID:27465625`** · **Tufano et al. 2017**, *JSCR* (cluster-set SR — power/velocity maintenance, NOT pump!).
- *Non-PubMed-indexed context only:* `Coleman et al. 2022` (*Int J Strength Cond*, `DOI:10.47206/ijsc.v2i1.135`) — **do NOT fabricate a PMID!**
- **Do not claim:** drop sets/myo-reps build *more* muscle than straight sets when volume/effort are matched, or that one study generalizes past `8–12 wk`.

### `GA-12` — Long Femurs, Short Torso Squat
- **`PMID:14636100`** · **Fry et al. 2003**, *JSCR* 17(4):629–633 (`n=7` trained men): blocking knee travel past toes shifts torque to hips/low back.
- **`PMID:29997725`** · **Demers et al. 2018**, *Int J Exerc Sci* 11(1):764–775 (`n=32`, unloaded squat): greater trunk/thigh ratio → lower ankle/knee angles; greater thigh/shank ratio → higher ankle/knee angles on narrower stances; wider stance helps long thighs/limited ankle mobility.
- **`PMID:30026952`** · **Lorenzetti et al. 2018**, *BMC Sports Sci Med Rehabil* 10:14 (`n=42`: 21 novice, 21 experienced): stance width & toe flare (`0°/21°/42°`) shift hip/knee moments & mediolateral knee travel; avoid extreme narrow-`42°` and wide-`0°`.
- **`PMID:28570490`** · **Glassbrook et al. 2017**, *JSCR* 31(9):2618–2634 (review): HBBS = more upright, greater knee flexion & quad demand; LBBS = more hip flexion/forward lean & posterior chain.
- **`PMID:23821469`** · **Hartmann et al. 2013**, *Sports Med* 43(10):993–1008 (review, >164 papers): deep squats with sound technique do NOT raise passive tissue injury risk vs supramaximal half/quarter squats.
- **`PMID:25506270`** · **Myer et al. 2014**, *Strength Cond J* 36(6):4–27 (back squat functional screening).
- **Do not claim:** one universal squat torso angle is "correct," or that femur ratio alone explains every butt-wink/lean (hip-socket depth & ankle mobility matter too; label segment ratios `"illustrative"`).

### `GA-13` — Flat Shoes vs. Lifting Heels
- **`PMID:33844006`** · **Pangan & Leineweber 2021**, *J Biomech Eng* 143(9):090801 (review, 14 studies): WL shoes lower trunk lean & increase plantarflexion vs running shoes/barefoot; external wedges give similar effects.
- **`PMID:22201687`** · **Sato et al. 2012**, *JSCR* 26(1):28–33 (`n=25`, 60% 1RM): `3.5°` foot segment angle, `22 mm` less trunk lean with WL shoes; peak thigh flexion n.s. (`p=0.37`).
- **`PMID:27096286`** · **Legg et al. 2017**, *J Sports Sci* 35(5):508–515 (`n=32`): WL shoes reduced ankle flexion, increased knee flexion & upright trunk (larger in experienced unloaded).
- **`PMID:28538320`** · **Charlton et al. 2017**, *JSCR* 31(6):1678–1687 (`n=14` trained men, **`2.5 cm`** wooden block): less forward trunk flexion & lower peak external hip moment (`p≤0.05`); NO difference in relative trunk-pelvis flexion (neutral spine NOT fixed by a wedge!).
- **`PMID:35877352`** · **Lu et al. 2022**, *Bioengineering* 9(7):301 (`n=20`, 10M/10F, OpenSim): heel raises altered ankle/knee work; increased knee moment/work & reduced hip work in males (note sex differences!).
- **`PMID:33670253`** · **Valenzuela et al. 2021**, *Sports* 9(2):27 (`n=30`, conventional & sumo DL): shod increased bar displacement, work, and lift time vs barefoot (no peak VGRF/PV boost!). **`PMID:29016477`** · **Hammer et al. 2018**, *JSCR* (`n=10`, DL: limited shoe effect except RFD/ML-COP).
- **Do not claim:** exact universal degree shifts (mark `~8–10°` illustrative per anthropometry!) or that raised heels automatically protect the lumbar spine.

### `GA-14` — Lifting Belt & Valsalva Mechanics
- **`PMID:17047531`** · **Kingma et al. 2006**, *Spine* 31(22):E833–9 (`n=9` exp lifters, up to 75% BW): **CRITICAL NUANCE** — tight stiff belt + inhalation cut spinal compression `~10%`, **driven by a mechanical moment generated by the belt itself rather than IAP alone** (IAP moment was small & offset by ab flexing moment)! Never over-claim "a belt holds nothing!"
- **`PMID:10619094`** · **Miyamoto et al. 1999**, *Clin Biomech* 14(2):79–87: belt raised erector spinae *intramuscular* pressure & rectus abdominis integrated EMG during Valsalva + leg lift.
- **`PMID:1533266`** · **Lander et al. 1992**, *MSSE* 24(5):603–609 (`n=5`, 8RM squat): IAP `25–40%` higher, faster reps (`3.34` vs `3.56 s`), VL/BF EMG higher; ES/EO n.s.
- **`PMID:2709981`** · **Harman et al. 1989**, *MSSE* 21(2):186–190 (`n=9`, 90% DL): belt boosted peak IAP & triggered IAP rise earlier relative to bar lift-off.
- **`PMID:11710410`** · **Zink et al. 2001**, *JSCR* 15(2):235–240 (`n=14`, 90% 1RM squat): faster bar speed with belt; NO EMG drop across trunk/leg muscles!
- **`PMID:3980383`** · **MacDougall et al. 1985**, *J Appl Physiol* 58(3):785–790 (`n=5` bodybuilders): peak arterial BP during leg press mean `320/250 mmHg` (one subject `>480/350`), single-arm curl `255/190`!
- **`PMID:23222073`** · **Hackett & Chow 2013**, *JSCR* 27(8):2338–2345 (review): brief Valsalva boosts IAP/trunk rigidity and is unavoidable `>80%` MVC; adverse vascular events unconfirmed in healthy lifters.
- **`PMID:31938009`** · **Blazek et al. 2019**, *Biol Sport* 36(4):373–386 (SR, 16 studies): squat IAP `>200 mmHg`, DL/row/leg press `161–176`, bench `79±44`.
- **Mandatory editorial caveats (backlog line `3619`):** Keep `~1–2 fingers` fit as a **coaching suggestion, not a measurement standard**; include **explicit hypertension / cardiovascular Valsalva safety note**; **NEVER imply a belt prevents injury**; include `"General education, not medical advice"`.

### `GA-15` — Bench Press Sticking Points
- **`PMID:26758462`** (`2016`) & **`PMID:27600146`** (`2017`) · **Kompf & Arandjelović**, *Sports Med* — sticking point reviews (bench/squat/deadlift).
- **`PMID:2779404`** · **Elliott et al. 1989**, *MSSE* 21(4):450–462 (`n=10` elite powerlifters): shoulder moment arm decreased throughout ascent; elbow moment arm hit *minimum* in sticking region; EMG stayed maximal → force-reduced transition after strain-energy phase!
- **`PMID:19812510`** (`2009`, `n=11`) & **`PMID:20373201`** (`2010`, `n=12`) · **van den Tillaar & Ettema** — sticking period begins `~0.2 s` after ascent onset, lasts `~0.9 s`, occurs in **both successful and unsuccessful** 1RMs, and only half of failures occurred strictly inside the sticking period (`2009`).
- **`PMID:26055260`** · **Gomo & van den Tillaar 2016**, *J Sports Sci* 34(3):232–238 (`n=12` powerlifters): sticking region did NOT fall at identical joint angles across narrow/medium/wide grips (joint-angle moment-arm specific!).
- **`PMID:33555823`** · **Mausehund et al. 2022**, *JSCR* 36(10):2685–2695 (`n=35`): narrower grip → bigger elbow moment + triceps/ant-delt/clavicular-pec EMG; wider grip → bigger shoulder moment + abdominal-pec EMG.
- **`PMID:21804421`** · **Duffey & Challis 2011**, *JSCR* 25(9):2442–2447 (`n=18`): outward lateral bar force `~26.3%` of vertical at 1RM (`23.7%` at 80%).
- **`PMID:28713459`** · **Saeterbakken et al. 2017**, *J Hum Kinet* 57:61–71 (`n=12`): wide/medium 6RM `5.8–11.1%` > narrow; incline `18.5–21.5%` < flat/decline.
- **Do not claim:** sticking point = always the exact weakest muscle directly at that instant; label J-path & torque bars `"illustrative"`.

---

## 3. Exact Studio Pass & Repo Validation Rules (Follow to Zero Errors & Zero Fixable Warnings)

For EACH project (`GA-11` through `GA-15`) under `projects/fitness/series-gym-advanced/<slug>/`:

1. **Research files:**
   - `research.json` (`specs/research-spec.json`, **NO `scene_blueprint`**, domain `health_life_sciences`, valid `visual_archetype` enums, `equations` + `spoken_form`, `phonetic_lexicon`).
   - `research.md` (core question, verified source table, evidence-graded claims, conflicting evidence, `do_not_claim`, caveats, plain-first translation table, 3D/MG notes, gym prop list).
   - `research/dossier.json` (`specs/fitness-dossier-spec.json`; **`strong` grade ONLY with SR/MA**; **every single source in `sources[]` MUST be cited by at least one claim in `claims[]`!**).
2. **Project, Brief, Story & Script:**
   - `project.json` (v2, `portrait 720×1280 @ 30 fps`, `sinew-lab`, `body-lab` v3, `fitness-explainer`, `voxcpm2` / `demo0001` / `podcast` / `allow_fallback: false`, `caption_preset: "sharp-teal"`, `pinecone-ambient` CC0 BGM `fade_out_sec: 1.8`, `-16 LUFS`).
   - `brief.json` (**IMPORTANT:** for **`mid`** films, `platforms` MUST be **`["instagram-reels", "youtube"]`** — NEVER `"youtube-shorts"`! For **`short`** films, `["instagram-reels", "youtube-shorts"]` is valid!).
   - `fitness.json` (pillar, form, `idea_id`, `rig3d`, `rig3d_status`, gaps noted honestly, gym props, MG devices, opening camera move).
   - `beatmap.json` (`short` = `reel-loop`, `mid` = `explainer-demonstration` with **re-hook every `35–45 s`**, **always include `global_direction.sound_design`**!).
   - `storyboard.json` (`mid`: `10–11` scenes, `<= 16 s`/scene; `short`: `6` scenes; `beats` spaced **`<= 2.2 s`** tail included; `on_screen_text` `<= 6` words, **zero slide notations, zero clinical muscle jargon** `MGL-013`; `direction.py` caps: `character <= 60%`, `>= 3` shot sizes on `mid`, `>= 4` archetypes on `mid`, `position` run `<= 2`, `camera` run `<= 2`, `transition` run `<= 2`; `caption_lane: "upper"` when lower charts/floor occupy bottom third).
   - `src/narration.json` (warm `"you"` plain-first language; `hook` first sentence **`<= 3.0 s` / `<= 7–8` words** with clear referents `MGL-001`; `slow` `0.93–0.96` on dense charts/proofs; `body-lab` word budget `<= 28 w/10s` normal; clean `tts_text` for abbreviations; for `short` films `GA-13`/`GA-14`, verify **zero `abstract-run` and pass `no-loop` check** by echoing the hook phrase cleanly in the final beat!).
   - `qa/story-review.json` (**3 distinct hook mechanisms**, Truth/Pull/Clear gates, `"chosen": true` on recommended, `named_things`, `ending`, `packaging`, **real SHA-256 `signed` hashes** computed against exact JSON files on disk, `"verdict": "in-progress"`!).
3. **Phase 3 Scaffolds (8 GB safe):**
   - `python3.12 scripts/studio.py sync <slug>` (syncs `1.20.1` `_studio/`).
   - Provisional `src/cues.js`, `src/captions.js`, `src/index.html` (`#F2F5F8`, `#00756D`, `#C2410C` warning only, `sharp-teal` literal `'Inter'`, valid bone anchor **`'hips'`** — NEVER `'pelvis'` even in comments!, `>= 0.55 s` muscle ramps, continuous linear close orbit, **zero boxes/pills/shadows `MGL-012`**, **zero HyperFrames-banned APIs**, custom unboxed SVG overlays flagged where kit lacks `heelWedge`/`liftingBelt`/`femurMorph`).
   - Run **`python3.12 scripts/studio.py formats <slug>`** after authoring `src/index.html` so `validate` doesn't fail on hash mismatch!
   - Provisional `audio/generate_bed_and_sfx.py` (`ROOT = HERE.parents[4]`, `mood='electronic'`, `bgm_track='pinecone-ambient'`, `bed_under_voice_db=22.0`, `sfx_peak=0.16`, `fade_out=1.8`, zero whooshes!).
4. **Update `series.json` & Validate ALL 5 (`0` errors, `0` fixable warnings!):**
   - Append `GA-11`–`GA-15` to `projects/fitness/series-gym-advanced/series.json` (`"status": "planned"`).
   - Verify with `python3.12`:
     - `scripts/validate-research.py projects/fitness/series-gym-advanced/<slug>/research.json`
     - `scripts/fitness.py dossier <slug>`
     - `scripts/beatmap.py validate <slug>`
     - `scripts/studio.py validate <slug>` *(only expected deferred warnings: `experimental capabilities`, `verdict is 'in-progress'`, `audio/bgm.wav not found`)*
     - `scripts/studio.py script <slug>` (`0 [WARN]`)
     - `scripts/studio.py direction <slug>` (`0 warning(s)`)
   - Update `series validate fitness/gym-advanced`, `module validate fitness`, and verify `node scripts/rig3d-check.js` if any new rig ID outside the 22 already verified is added.
   - *(Leave `RESEARCH-SUMMARY-GA11-GA20.md` and `HANDOFF-16GB-GA11-GA20.md` for the end of `prompt-04` so both batches land together cleanly!)*
