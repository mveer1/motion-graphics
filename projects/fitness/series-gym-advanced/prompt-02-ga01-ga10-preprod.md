# Prompt 02 — Initiate `GA-01` to `GA-10` (Deep Research, Story, Hooks, Scaffolds — 8 GB Pass)

> **Run second** (immediately after `prompt-01-series-init-style.md` completes cleanly).  
> **Host:** 8 GB Apple Silicon M2 (`apple-silicon-8gb`).  
> **Source backlog:** `docs/project-idea-candidates.md` §1 (`GA-01` through `GA-10`).  
> **Series standard:** `projects/fitness/series-gym-advanced/SERIES-INSTRUCTIONS.md` (portrait `720×1280 @ 30 fps`, **`30 s – 3 min`**, cool alabaster-slate `#F2F5F8`, electric teal `#00756D` accent, `sharp-teal` bare captions, restrained light gym props + detailed accurate 3D Tibi, faster/longer multi-stage camera choreography, `pinecone-ambient` CC0 BGM).  
> **Main priority:** **Research deeply and spend real time on it.** These are nuanced intermediate/advanced sports-science topics — verify every single paper, meta-analysis, trial, sample size, limitation, and preprint status directly from **Europe PMC REST API (`resultType=core`)** (plus `search_web` only if Europe PMC lacks a recent 2024–2026 preprint/consensus, flagging preprints clearly as *non-peer-reviewed*!). Zero fabricated citations, zero fake numbers, zero dogma (`MGL-010`).

---

## 0. Hard Boundaries — What Stays for the 16 GB Mac (DO NOT Run Here)
- **VoiceStudio `voxcpm2` narration synthesis** (`mlx-community/VoxCPM2-8bit`, `demo0001`, `podcast`, `allow_fallback: false` — hard 16 GB host requirement).
- **Whisper `small.en` `audio/words.json` alignment** and `studio.py captions <slug> --timing words`.
- **Running `audio/generate_bed_and_sfx.py`** to write `audio/bgm.wav` / `audio/sfx-track.wav` (author the template scripts with symbolic placeholders; trim/mix after `voxcpm2` measures exact duration on 16 GB!).
- **Batch final HyperFrames MP4 renders** (`studio.py build`), **`media-critic`**, **`fitness-qa` on final MP4s**, and **`qa/fitness-signoff.json`**.
- **Never fabricate owner approvals** (`HITL-2` hook selection or `HITL-3` sign-off -> keep `qa/story-review.json` `"verdict": "in-progress"` with the recommended option marked `"chosen": true`!).

---

## 1. Exact Scope: `GA-01` Through `GA-10` (Fitted to `30 s – 3 min` Portrait!)

Three items (`GA-01`, `GA-05`, `GA-07`) were originally sketched as `long` (6–9 min) in `docs/project-idea-candidates.md`. Per the owner's **`30 s – 3 min` rule** and **`MGL-009` complexity budgets** (`specs/video-types.json`: `short` = 1 mechanism, `<= 3` new terms; `mid` = 1 mechanism + 1 worked case OR 2 linked mechanisms, `<= 6` new terms), **tightly scope them cleanly** rather than cramming 8 minutes into 3 minutes!

| ID | Slug | Title | Form & Target Dur | Core Mechanism / Focus Scope (`MGL-009`) | Key Research Targets (Verify Live on Europe PMC!) |
|---|---|---|---|---|---|
| `GA-01` | `volume-paradox-advanced` | Why Getting Stronger Forces Less Volume | **`mid`** (`160–175 s`) | Load-vs-fatigue paradox: absolute load climb raises systemic/joint cost per hard set; weekly volume plateaus (diminishing returns) | Schoenfeld 2017 volume meta (`PMID:27433992`); Pelland/Baz-Valle recent dose-response meta/reviews (flag preprints explicitly!); Refalo/Robinson proximity-to-failure + systemic cost; connective tissue / recovery load literature |
| `GA-02` | `rir-reps-short-of-failure` | Why Your "Hard" Sets Leave 4 Reps Behind | **`mid`** (`150–165 s`) | Discomfort (burn/breath) vs true proximity to failure (involuntary bar slowdown); RIR calibration accuracy | Zourdos 2016 / Hackett 2012/2017 / Steele 2017 / Halperin 2022 RIR-prediction accuracy meta-analysis; Refalo 2023 proximity-to-failure meta (`PMID:36334240`); Robinson 2024 dose-response; Henneman size principle textbook/review |
| `GA-03` | `cns-fatigue-myth` | Your "Fried CNS" Isn't Your Nervous System | **`mid`** (`145–160 s`) | Fast central drive recovery (min–hrs) vs slow peripheral damage/glycogen/tendon strain (days) | Gandevia 2001 / Taylor / Carroll 2017 / Latella / Place central vs peripheral fatigue timescale reviews; Barnes 2017 deadlift/squat acute vs delayed fatigue; honest caveat on prolonged extreme eccentric/endurance central drops |
| `GA-04` | `deload-vs-week-off` | Deload Week vs. Full Week Off | **`mid`** (`145–165 s`) | 7 days off: myofibrillar preservation vs glycogen/water flattening, fatigue drop, skill groove | Coleman et al. 2024 deload RCT (PeerJ!); Bell et al. 2023 deload consensus Delphi study; Ogasawara 2013 detraining/retraining; Bosquet/Mujika tapering reviews |
| `GA-05` | `masked-strength-fitness-fatigue` | Too Tired to Show Your Strength | **`mid`** (`155–175 s`) | Banister fitness–fatigue two-curve model (preparedness = fitness − fatigue) + functional vs non-functional overreaching | Banister 1975 / Calvert 1976 / Busso / Chiu & Barnes 2003 fitness–fatigue reviews; Bell 2020 / Meeusen 2013 overreaching consensus; tapering performance rebound meta-analyses |
| `GA-06` | `lengthened-partials-vs-full-rom` | Lengthened Partials: Tool or Ego Lifting? | **`mid`** (`155–175 s`) | Stretch-mediated tension mechanics; exclusive vs beyond-failure partials; where top tension dies vs barbell lifts | Wolf et al. 2023 partial vs full ROM meta-analysis; Pedrosa 2022/2023 leg extension & curl; Kassiano 2023 (`PMID:36662126`, `37015016`); Varovic 2025 Bayesian meta (`PMID:40570881`); Maeo 2021/2023; Larsen 2025 (`PMID:39699974`) + **2024–2026 trained-lifter partial ROM trials (e.g., Wolf/Maeo/Larsen)!** |
| `GA-07` | `stimulus-to-fatigue-ratio` | Why Bodybuilders Ditch Heavy Barbells | **`mid`** (`155–175 s`) | SFR heuristic (NOT a lab unit!) via 2 sharp swaps: conventional DL vs RDL, barbell row vs chest-supported row | Martín-Fuentes 2020 deadlift review (`PMID:32107499`); Fenwick/McGill 2009 row spine loads (`PMID:19620925`); Coratella/Schoenfeld stability & free-weight vs machine hypertrophy/EMG RCTs; explicitly state SFR is a coaching framework! |
| `GA-08` | `junk-volume-explained` | Where Hard Work Turns Into Junk Volume | **`mid`** (`140–160 s`) | Intra-session per-set drop-off vs weekly unrecovered volume; splitting 12 sets across 2 days vs 1 marathon day | Schoenfeld 2017 (`PMID:27433992`) & 2019 frequency meta (`PMID:30558493`); Barbalho / Ralston / Dankel / Brigatto / Pelland per-session volume ceiling & distribution studies |
| `GA-09` | `lifting-straps-vs-raw-grip` | Are Lifting Straps Cheating Your Back? | **`short`** (`48–58 s`) | Grip 0 RIR bottleneck before lats hit failure; warm up raw, strap top sets, train grip separately | Coswig et al. 2015 / Valério / Trajković / lifting straps vs strapless deadlift/row grip & back EMG/rep-output studies; anatomy of finger flexors vs lats/traps |
| `GA-10` | `sixty-second-rest-intervals` | Why 60-Second Rests Shrink Your Sets | **`mid`** (`135–155 s`) | Phosphocreatine recharge (~2–3 min) & rep-volume decay across sets; compounds vs small isolations & antagonist supersets | Schoenfeld et al. 2016 (`PMID:26605805` — verify!) rest-interval RCT; Singer et al. 2024 Bayesian rest-interval meta-analysis (verify exact PMID/preprint status!); Grgic et al. 2017/2018 systematic review; Robbins/Paz antagonist superset studies |

*(Check `docs/project-idea-candidates.md` before starting each topic so every Reddit/YouTube audience question and caveat from the backlog is addressed!)*

---

## 2. Exact Studio-Orchestrator Pass Per Project (`GA-01` to `GA-10`)

Execute **Phase 1 + Phase 2 + non-16 GB Phase 3 prep** cleanly for ALL 10 projects under `projects/fitness/series-gym-advanced/<slug>/`:

### Step A — Deep Verified Research (Spend Maximum Effort Here!)
1. Query **Europe PMC REST API** (`resultType=core`, full abstracts read verbatim — verify every PMID, DOI, authors, journal, year, `n`, duration, design, exact findings, limitations, conflicts, and **preprint vs peer-reviewed status**!).
2. Where a 2024–2026 landmark paper is a SportRxiv/OSF preprint (e.g., Pelland volume, Singer rest intervals, Wolf lengthened partials), verify publication status via `search_web` / Europe PMC and **label preprints explicitly** (`"preprint, not yet peer-reviewed"`). Never fabricate a PMID, DOI, percentage, or quote!
3. Write **three** research deliverables per project:
   - `research.json` (`specs/research-spec.json`, **NO `scene_blueprint`**, valid domain `health_life_sciences`, exact `visual_archetype` enums, biomechanical/physiological `equations` + `spoken_form`, `phonetic_lexicon` for terms like `R-I-R`, `S-F-R`, `C-N-S`, `P-C-r`, `M-E-V`, `M-R-V`, `R-D-L`).
   - `research.md` (deep synthesis: core question, verified sources table, evidence-graded claims table, **explicit conflicting evidence**, **`do_not_claim`**, **preprint/sample caveats**, plain-first language translation table, 3D scene & motion-graphic design notes, and gym prop list!).
   - `research/dossier.json` (`specs/fitness-dossier-spec.json`, `strong` grade **ONLY** when backed by a systematic review or meta-analysis, `verified_via` naming exact Europe PMC abstract + read date, validated via `python3.12 scripts/fitness.py dossier <slug>` with `0` errors!).

### Step B — Format, Brief, Hooks, Beatmap, Storyboard & Draft Script
1. `project.json` (`specs/video-spec.json` v2): `portrait 720×1280 @ 30 fps`, `sinew-lab`, `body-lab` v3, `fitness-explainer`, `timing.source: "narration"`, `voice_preset: "fitness"`, `provider: "voicestudio"`, `model: "voxcpm2"`, `profile_id: "demo0001"`, `effect_preset: "podcast"`, `allow_fallback: false`, `caption_preset: "sharp-teal"`, `music: { enabled: true, file: "audio/bgm.wav", license: "CC0 1.0 — pinecone-ambient by evanjones4 (assets/audio/bgm/electronic/pinecone-ambient.wav)", fade_out_sec: 1.8 }`, `sfx: true`, `captions: true`, `-16 LUFS`.
2. `brief.json` (`specs/brief-spec.json` v1): strict JSON, **2 distinct creative directions**, `selected_direction: "alabaster-teal-gym"`, `video_type`: `"short"` (`GA-09`) or `"mid"` (all others), `formats: ["portrait"]`, `platforms: ["instagram-reels", "youtube-shorts"]`, `voice.personality: "sinew-coach"`, `research.required: true`, `categories: ["fitness", "science"]`.
3. `fitness.json`: pillar, form, `idea_id` (`GA-01`..`GA-10`), `rig3d` / `rig3d_status`, background gym props, motion-graphic devices, opening camera move.
4. `beatmap.json` (`specs/beatmap-spec.json`):
   - `GA-09` (`short`): `reel-loop` arc (`48–58 s`).
   - `GA-01..GA-08, GA-10` (`mid`): **`explainer-demonstration`** arc (`Hook -> Context -> Explanation -> Demonstration -> Conclusion`), **re-hook every `35–45 s`** (explicitly recorded on beats/scenes!), `<= 1/3` anchor beats, every factual claim linked to a real `research.json` URL!
5. `storyboard.json` (`specs/storyboard-spec.json`):
   - Rich `mid` storyboards (`8–12` scenes, `<= 16 s` per scene per `body-lab`!) and crisp `short` storyboard (`6` scenes for `GA-09`).
   - **Faster, longer multi-stage camera choreography** on every scene (`push-in`, `orbit`, `track`, `dolly`, `whip-pan`, `pull-back`, `match-move` — zero adjacent monotony, zero accidental freezes!).
   - **Restrained light gym studio background props** named explicitly per scene (e.g., matte squat rack, flat bench, cable column, dumbbell rack, stacked plates in `#E5EBF2` / `#CDD6E2` — **never** cluttering Tibi!).
   - **Layered analytical motion-graphic overlays** (sharp unboxed dual-curve charts, RIR/velocity gauges, PCr recharge bars, Banister curves, SFR scales, sarcomere/tension diagrams, split-screen comparisons — `device` field optional or valid from `specs/explanation-devices.json`, zero boxes/pills/slide notations `MGL-012`!).
   - `pace` + `beats` spaced `<= 2.4 s` (tail included!), `on_screen_text` `<= 6` words per card (zero formal slide notations!), `caption_lane` (`lower` default, `upper` when floor/props/lower-chart fill the bottom third!), `visual_hook`, `why`, `mechanism.steps`, `transition_out`.
   - **Rotate opening camera moves & opening motion-graphic techniques** so **0 consecutive videos** repeat the same opening!
6. `src/narration.json`: warm, clear, intermediate-friendly `"you"` script (introduces any technical term in plain words first, deliberate `slow` `speed: 0.93–0.96` on dense charts/proofs and `normal`/`fast` `1.04–1.12` elsewhere per `MGL-003`!), clean `tts_text` for abbreviations (`R-I-R`, `S-F-R`, `C-N-S`, `P-C-r`, `R-D-L`, `M-E-V`, `M-R-V`), **zero clinical muscle jargon**, inside `body-lab` word budget (`<= 28 w/10s` normal, `<= 25.2` slow, `<= 30.8` fast!).
7. `qa/story-review.json`: **3 genuinely distinct hook directions** from different mechanisms (`specs/hook-formulas.json`), Truth/Pull/Clear gates passed (`MGL-001`), recommended option marked `"chosen": true` + `chosen_why`, `goal` + share trigger + emotion, `scope` (confirming within `short` or `mid` budget!), `pace_map`, `named_things` (**every acronym/metric/axis explained cleanly without crowding the screen, `MGL-002`**!), `ending` (`MGL-006`), `packaging` (title, cover frame/text, search phrase, caption first line, AI disclosure, general-education line, next film in series), SHA-256 `signed` hashes, `"verdict": "in-progress"` pending `HITL-2`/`HITL-3` owner confirmation!

### Step C — 3D Rig Verification & Non-16 GB Phase 3 Scaffolds
1. Audit every Tibi movement used across `GA-01`–`GA-10` against `src/studio/kits/fitness/exercises3d.js` (e.g., squat, deadlift, RDL, bench, barbell row, curl, lateral raise, calf raise, leg curl, leg extension, hip thrust) — verify existing rigs with `node scripts/rig3d-check.js <ids>` (note if `barbell-bench-press` or `barbell-bent-over-row` was already fixed/added in `gym-exercises/temp-prompt-21-12-2026.md`!).
2. Sync `_studio/` (`python3.12 scripts/studio.py sync <slug>` — ~`2.5 MB` each = `~25 MB` total).
3. Author **provisional** (clearly marked!) `src/cues.js`, `src/index.html` (light `#F2F5F8` alabaster-slate canvas, restrained light gym background props, `#00756D` electric teal accent, `sharp-teal` captions chained with `.schedule(tl)`, zero boxes/pills/slide notations, custom unboxed SVG data/gauge/curve layers synced via `T3.bind`, valid `'hips'` anchor, `>= 0.55 s` muscle ramps, continuous linear close orbit, **zero HyperFrames-banned APIs**!), and `audio/generate_bed_and_sfx.py` (`ROOT = HERE.parents[4]`, `mood='electronic'`, `bgm_track='pinecone-ambient'`, `bed_under_voice_db=22.0`, `sfx_peak=0.16`, `fade_out=1.8`, word-snapped micro-SFX, zero whooshes!).
   *(Note: if any data/chart animation in `src/index.html` uses DOM/SVG without 3D Tibi, keep the exact same `#F2F5F8` + `#00756D` unboxed razor-sharp visual language!)*

### Step D — Validate All 10 Projects + Series + Docs
1. Update `projects/fitness/series-gym-advanced/series.json` with all 10 new members (`"status": "planned"`, matching `"video_type": "short"|"mid"`).
2. Run **full `python3.12` validation sweep** on ALL 10 new projects (fix every real error or warning to 0!):
   - `python3.12 scripts/validate-research.py projects/fitness/series-gym-advanced/<slug>/research.json`
   - `python3.12 scripts/fitness.py dossier <slug>`
   - `python3.12 scripts/beatmap.py validate <slug>`
   - `python3.12 scripts/studio.py validate <slug>`
   - `python3.12 scripts/studio.py script <slug>` (verify pacing, re-hooks, `named_things`, no dangling acronyms!)
   - `python3.12 scripts/studio.py direction <slug>`
   - `python3.12 scripts/studio.py series validate fitness/gym-advanced`
   - `python3.12 scripts/studio.py module validate fitness`
   - `python3.12 scripts/workspace-governance.py`
3. Write **`projects/fitness/series-gym-advanced/RESEARCH-SUMMARY.md`** (master table of `GA-01`–`GA-10`, PMIDs, preprints flagged, hooks, re-hooks, durations, opening camera + MG rotation, gym props, rig status, open evidence nuances).
4. Write **`projects/fitness/series-gym-advanced/HANDOFF-16GB.md`** — complete ready-to-paste handoff prompt for the **16 GB Mac** covering: everything verified here, exact `pinecone-ambient` human listen + Earshot check, `HITL-2`/`HITL-3` owner hook confirmation, exact `voxcpm2` (`demo0001`, `podcast`, `--no-fallback`) synthesis -> Whisper `words.json` -> `studio.py captions` (`sharp-teal`) -> snap `src/cues.js` & `generate_bed_and_sfx.py` -> `frame-review.py` contact-sheet inspection -> `studio.py build` -> `fitness-qa.py` + `fitness-gates.py` + `media-critic` -> human audio listen & `qa/fitness-signoff.json` (`G1`/`G3`)!
5. Check `git status -s` (leave zero stray scratch files inside the repo; remind owner that active `projects/` are tracked in git per updated `.gitignore` / `MGT-013`).
