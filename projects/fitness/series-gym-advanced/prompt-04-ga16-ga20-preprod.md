# Prompt 04 — Initiate `GA-16` to `GA-20` (Deep Research, Story, Hooks, Scaffolds — 8 GB Pass)

> **Prerequisites:** Run **after** `prompt-03-ga11-ga15-preprod.md` completes cleanly. `GA-01`–`GA-10` (including `GA-10`) and the 4 legacy folders are already locked — **do NOT modify or duplicate them.**  
> **Host:** 8 GB Apple Silicon M2 (`apple-silicon-8gb`).  
> **Source backlog:** `docs/project-idea-candidates.md` lines `346–443` + editorial caveat line `3620`.  
> **Series standard:** `projects/fitness/series-gym-advanced/SERIES-INSTRUCTIONS.md` (portrait `720×1280 @ 30 fps`, **`30 s – 3 min`**, cool alabaster-slate `#F2F5F8`, Electric Teal `#00756D` AA accent, Signal Orange `#C2410C` warning only, `sharp-teal` bare captions, `Studio.version` `1.20.1`, restrained `#E5EBF2`/`#CDD6E2` light gym props, detailed 3D Tibi, `pinecone-ambient` CC0 BGM).

---

## 0. Hard Boundaries — What Stays for the 16 GB Mac (DO NOT Run Here)
- **VoiceStudio `voxcpm2` narration synthesis** (`mlx-community/VoxCPM2-8bit`, `demo0001`, `podcast`, `allow_fallback: false` — hard 16 GB host requirement).
- **Whisper `small.en` `audio/words.json` alignment** and `studio.py captions <slug> --timing words`.
- **Running `audio/generate_bed_and_sfx.py`** to write `audio/bgm.wav` / `audio/sfx-track.wav` (author template scripts only with symbolic placeholders!).
- **Batch final HyperFrames MP4 renders** (`studio.py build`), **`media-critic`**, **`fitness-qa` on final MP4s**, and **`qa/fitness-signoff.json`**.
- **Never fabricate owner approvals** (`qa/story-review.json` stays `"verdict": "in-progress"` with `"chosen": true` on recommended hook).
- **Repo hygiene:** Keep scratch scripts/JSON outside the repo. Do NOT revert pre-existing uncommitted changes or run `studio.py upgrade --all`.

---

## 1. Exact Scope: `GA-16` Through `GA-20` (Fitted to `30 s – 3 min` Portrait)

`GA-17` (`long` 6–8 min) and `GA-20` (`long` 7–8 min) are tightened cleanly to **`mid`** (`<= 175 s`) per the **`30 s – 3 min` portrait rule** and **`MGL-009` complexity budgets**:
- **`GA-17`** focuses tightly on **recovery-as-a-fixed-budget + exercise priority + maintenance reallocation** (1 concrete swap example: side delts/arms vs steady legs — drop tangents!).
- **`GA-20`** focuses tightly on **adaptive thermogenesis (real, NOT damage) + diet-break/refeed trials (MATADOR vs ICECAP/Siedler) + post-cut water/glycogen jump**, with one crisp evidence-gap verdict on **reverse dieting** (`PMC12381988` preliminary conference abstract only!).

Opening moves & MG devices continue cleanly from **`GA-15`** (`Low-angle J-path track` + `live bar J-path + velocity-dip curve`) with **zero adjacent repeats** across all 20 videos:

| ID | Slug | Title | Form & Target Dur (Scenes) | Opening Camera Move | Opening MG Device | Core Mechanism / Scope (`MGL-009`) | Verified 3D Rigs (`rig3d-check.js`) & Flagged Gaps |
|---|---|---|---|---|---|---|---|
| `GA-16` | `paused-reps-elastic-recoil` | What Two Silent Seconds at the Bottom of a Lift Really Do | **`short`** `48–56 s` (`6`) | **Split-frame vertical drop** (bounce vs 2 s hold) | **Exponential spring-coil decay curve** (`t½ = 0.85 s`, `Wilson 1991`) | Stretch-shortening cycle rebound decays exponentially with pause length (`t½ = 0.85 s` on bench press!); 1–2 s pause strips bounce, demands control & raw force from dead stop. | Verified: `barbell-bench-press`, `squat`, `calfraise`. **GAP:** No 3D spring mesh → custom hairline tendon-spring SVG fading over `0 → 2.0 s` beside live 3D rep! |
| `GA-17` | `specialization-blocks-budget` | Why Trying to Grow Everything at Once Stalls Your Weakest Muscle | **`mid`** `155–168 s` (`11`) | **Pull-back reveal from lagging arm** → studio | **Fixed weekly recovery budget bar** (maintenance ↔ priority reallocation) | Recovery budget + `Nunes 2021` priority/order effect (strength edge first; hypertrophy needs volume shift) + low-systemic-cost vs high-cost muscles. **Flag:** no direct RCT of "specialization blocks" yet! | Verified: `raise`, `curl`, `hammer-curl`, `incline-dumbbell-curl`, `squat-rack`, `cable-triceps-pushdown`. **No rig gap.** |
| `GA-18` | `maintenance-volume-minimum` | How Shockingly Few Sets Keep the Muscle You Already Built | **`short`** `50–58 s` (`6`) | **Sweeping high-angle 3/4 orbit** | **Build vs. Maintain vessel meter + locked Effort dial** | Keeping muscle needs far less *volume* than building (`1/3` or `1/9` in young adults, `Bickel 2011`), **if effort/load stays high** — older adults (`60–75`) need more! | Verified: `leg-extension`, `squat-rack`, `barbell-bench-press`. **No rig gap.** (`direction.py`: keep Tibi `<= 60%`!) |
| `GA-19` | `mini-cuts-vs-long-cuts` | Why Some Lifters Cut Hard for 5 Weeks Instead of Dieting for 5 Months | **`mid`** `148–162 s` (`10`) | **Wide horizontal timeline dolly** (52-week rail) | **Dual 52-week bulk/cut calendar waves** (long cut vs 4–5 wk mini-cuts) | Time-in-surplus trade-off: `3–6 wk` steeper deficit mid-bulk vs `20-wk` grind; why wk 1–2 includes water/glycogen + lean-mass protection caveats (`Garthe 2011`, `Murphy 2022`). **Zero "reset/P-ratio" hype!** | Verified: `squat-rack`, `barbell-bench-press` (calendar-led, Tibi share `<= 45%`!). **No rig gap.** |
| `GA-20` | `diet-breaks-reverse-dieting` | Do Diet Breaks and Reverse Diets Actually "Fix" Your Metabolism? | **`mid`** `160–172 s` (`11`) | **Push-in pivot on bathroom scale → dual dials** | **Dual dial ("Metabolic Rate" vs "Glycogen & Adherence") + scale-jump stack** | Real adaptive thermogenesis (NOT damage) vs hype: MATADOR (obese men) vs ICECAP/Siedler (trained lifters = tied fat loss, better hunger/disinhibition/endurance); post-cut scale jump = water + glycogen + food! | Verified: `barbell-bench-press`, `leg-extension` (data/physiology-led, Tibi share `<= 40%`!). **No rig gap.** |

---

## 2. Verified Research Seed Pack (Re-verify Verbatim on Europe PMC Before Writing Dossiers!)

> **CRITICAL CORRECTION CAUGHT ON 2026-12-21:** Do **NOT** cite `PMID:33630879` as Peos 2021 ICECAP primary — Europe PMC confirmed `33630879` is an ophthalmology study! The **REAL** Peos 2021 ICECAP primary RCT PMID is **`33587549`** (`DOI:10.1249/mss.0000000000002636`).

### `GA-16` — Paused Reps / Elastic Recoil Decay
- **`PMID:2020276`** · `DOI:10.1249/00005768-199103000-00016` · **Wilson, Elliott & Wood 1991**, *MSSE* 23(3):364–370 (`n=12` experienced male lifters, `95%` max bench press): prior-stretch augmentation decayed as a negative exponential with pause duration, **`half-life = 0.85 s`** (`p<0.01`). *(If showing remaining recoil at `2.0 s`, state explicitly it is calculated from Wilson's `0.85 s` bench-press exponential model, NOT a universal constant for every lift or tendon!)*
- **`PMID:2022574`** · `DOI:10.1152/jappl.1991.70.2.825` · **Wilson et al. 1991**, *J Appl Physiol* 70(2):825–833 (`n=12`): series elastic component stiffness inversely correlated with stretch benefit (`r=-0.718`, `p<0.01`).
- **`PMID:10899328`** · **Komi 2000**, *J Biomech* 33(10):1197–1206 (review): SSC combines stored elastic energy + short-latency stretch reflex.
- **`PMID:10601154`** · **Kubo et al. 1999**, *J Appl Physiol* 87(6):2090–2096 (`n=31`): tendon/aponeurosis compliance underpins countermovement elastic storage/recoil.
- **`PMID:33541232`** · `DOI:10.1177/1941738120977861` · **García-Ramos et al. 2021**, *Sports Health* 13(4):373–379 (`n=113`, 87M/26W): touch-and-go bench 1RM exceeded concentric-only by **`7.80%` (men) / `7.62%` (women)** direct (`8.29%` / `7.49%` RTF).
- **`PMID:31827348`** · **Martínez-Cava et al. 2019**, *JSSM* 18(4):645–652 (`n=42`): ROM & sticking region shift load-velocity & 1RM.
- **Do not claim:** paused reps always drop 1RM by a fixed `15%` (García-Ramos saw `~7.6–7.8%` bench difference!) or guarantee fewer injuries.

### `GA-17` — Specialization Blocks & Recovery Budget
- **`PMID:32077380`** · `DOI:10.1080/17461391.2020.1733672` · **Nunes et al. 2021**, *EJSS* 21(2):149–157 (**SR/MA**, 11 studies): exercise order drove **largest strength gains in the FIRST exercise** (`MJ-first ES=0.32, p=0.034`; `SJ-first ES=-0.58, p=0.032`); **overall hypertrophy n.s. (`ES=0.03, p=0.862`)**! Be honest: putting a muscle first protects *output/strength*, while growth prioritization relies on reallocating *sets/recovery* too!
- **`PMID:22292516`** · **Simão et al. 2012**, *Sports Med* 42(3):251–265 (review): acute rep output highest at the start of a session.
- **`PMID:41343037`** · `DOI:10.1007/s40279-025-02344-w` · **Pelland et al. 2026**, *Sports Med* 56(2):481–505 (**peer-reviewed SR/MA**, 67 studies, `n=2,058`): fractional set volume shows diminishing returns (more pronounced for strength).
- **`PMID:35291645`** · **Baz-Valle et al. 2022**, *J Hum Kinet* 81:199–210 (SR/MA, 6–7 RCTs): `12–20` weekly sets standard range in young trained men; triceps favored high volume (`p=0.01`), quads/biceps n.s. vs moderate.
- Cross-reference **`PMID:21131862`** (`Bickel 2011`) & **`PMID:33629972`** (`Spiering 2021`) for dropping thriving muscles to maintenance.
- **Explicit evidence gap:** **No long-term human RCT directly compares a `6–12 wk` specialization block vs balanced programming** — label block durations & set ratios strictly as *evidence-informed coaching guidelines*.

### `GA-18` — Maintenance Volume
- **`PMID:21131862`** · `DOI:10.1249/mss.0b013e318207c15d` · **Bickel, Cross & Bamman 2011**, *MSSE* 43(7):1177–1187 (**RCT**, `n=70`, young `20–35` vs older `60–75`; 16 wk `3 d/wk` → 32 wk detraining vs `1/3` vs `1/9` dose): **young kept muscle size at BOTH `1/3` and `1/9`** (`1/3` actually added myofiber size!); **older adults did NOT maintain myofiber size at those reduced doses the same way**; strength largely held through detraining with only slight late decline.
- **`PMID:33629972`** · `DOI:10.1519/jsc.0000000000003964` · **Spiering et al. 2021**, *JSCR* 35(5):1449–1458 (narrative review): young = `1 session/wk`, `1 set/exercise` *if intensity/load stays high* (up to 32 wk); older = `~2 sessions/wk`, `2–3 sets/exercise` at high intensity.
- **`PMID:3246465`** · **Graves et al. 1988**, *Int J Sports Med* 9(5):316–319 (`n=50`): reduced frequency preserved strength far better than stopping (`0 d/wk` lost `68%` of gained isometric knee-extension strength!).
- **Caveat:** Bickel started with **previously untrained** participants — very advanced/high-volume lifters may sit slightly above `1/9`; NEVER promise zero loss for everyone on 1 set forever.

### `GA-19` — Mini-Cuts vs. Long Cuts
- **`PMID:21558571`** · `DOI:10.1123/ijsnem.21.2.97` · **Garthe et al. 2011**, *IJSNEM* 21(2):97–104 (**RCT**, `n=24` elite athletes, 4×/wk RT): slow `0.7%/wk` (`8.5 wk`, `-19%` kcal) vs fast target `1.4%/wk` (actual `1.0%/wk`, `5.3 wk`, `-30%` kcal) — **slow gained LBM `+2.1%` vs fast `-0.2%` (`p<0.01`)**.
- **`PMID:34623696`** · `DOI:10.1111/sms.14075` · **Murphy & Koehler 2022**, *SJMSS* 32(1):125–137 (**SR/MA**): energy deficit impairs lean-mass gains (`ES=-0.57, p=0.02`), NOT strength (`ES=-0.31, p=0.28`); deficits **`>500 kcal/d`** prevented lean-mass gain! *(Essential honest tension against aggressive mini-cuts!)*
- **`PMID:24864135`** · **Helms et al. 2014**, *JISSN* 11:20 (`0.5–1%/wk`, protein `2.3–3.1 g/kg` LBM); **`PMID:32148575`** · **Roberts et al. 2020**, *J Hum Kinet* 71:79–108 (`1.8–2.7 g/kg` protein, slower `≤0.5%/wk` for contest prep).
- **`PMID:28698222`** · **Morton et al. 2018**, *BJSM* 52(6):376–384 (**SR/MA**, 49 studies, `n=1,863`): breakpoint `~1.62 g/kg/d` for building FFM; **`PMID:23739654`** · **Pasiakos et al. 2013**, *FASEB J* (`n=39`, 21-day `40%` deficit: `1.6` & `2.4 g/kg/d` protected MPS vs `0.8`).
- **`PMID:10865771`** · **Forbes 2000**, *Ann N Y Acad Sci* 904:359–365: leaner bodies & steeper deficits lose a higher *fraction* as lean tissue.
- **Mandatory editorial caveats (backlog line `3620`):** **NO direct RCT compares a 4–6 wk mid-bulk mini-cut vs a 20-wk continuous cut!** NEVER claim mini-cuts "reset metabolism," "boost insulin sensitivity," or "magically improve P-ratio." Frame them strictly as a time-in-surplus & diet-fatigue trade-off.

### `GA-20` — Diet Breaks, Refeeds & Reverse Dieting
- **`PMID:28925405`** · `DOI:10.1038/ijo.2017.206` · **Byrne et al. 2018 (MATADOR)**, *Int J Obes* 42(2):129–138 (`n=51` obese men, `36` completers; `8×2 wk` ER + `7×2 wk` balance = `30 wk` vs `16 wk` CER): INT lost more weight (`14.1` vs `9.1 kg`) & smaller adjusted REE drop (`-360` vs `-749 kJ/d`). **Caveat:** non-athletic obese men, high attrition (`15/51`).
- **`PMID:33587549`** · `DOI:10.1249/mss.0000000000002636` · **Peos et al. 2021 (ICECAP primary)**, *MSSE* 53(8):1685–1698 (`n=61` RT adults, 32W; `4×3 wk` + `3×1 wk` breaks = `15 wk` vs `12 wk` CER, ITT): **NO diff** in FM (`p=0.321`), FFM (`p=0.309`), BW (`p=0.283`), REE, hormones, strength, or endurance — **lower hunger (`p=0.002`) & desire to eat (`p=0.014`), higher satisfaction (`p=0.016`) & PYY (`p=0.034`)!**
- **`PMID:33630880`** · `DOI:10.1371/journal.pone.0247292` · **Peos et al. 2021 (ICECAP secondary)**, *PLoS One* (`n=26`): 1-wk carb break raised BW **`+0.6 kg`** & FFM **`+0.7 kg`** (water/glycogen!), leg muscular endurance up, hunger/irritability down!
- **`PMID:33467235`** · `DOI:10.3390/jfmk5010019` · **Campbell et al. 2020**, *JFMK* 5(1):E19 (`n=27` RT, 7 wk, 2-day carb refeed/wk): similar FM loss; RF better preserved FFM (`-0.4` vs `-1.3 kg`, `p=0.006`) & RMR (`-38` vs `-78 kcal`) — note hydration/small-`n` caveat!
- **`PMID:37181269`** · `DOI:10.5114/jhk/159960` · **Siedler et al. 2023**, *J Hum Kinet* 86:117–132 (`n=38` RT women, 6 wk ER vs `3×2 wk + 1 wk` break = `8 wk`): **NO diff** in body comp or RMR (`p>0.05`); lower disinhibition (`p<0.01`)!
- **`PMID:37827491`** · **Schroor et al. 2024**, *Adv Nutr* (SR/MA, 28 trials of TRE/ADF/5:2 vs CER) & **`PMID:36177730`** · **Kim et al. 2022** (16 RCTs, `n=1,438`): general-adult IER not superior to CER *(note fasting/5:2 ≠ athlete diet breaks!)*.
- **`PMID:24571926`** · **Trexler et al. 2014**, *JISSN* 11(1):7 (review): adaptive thermogenesis is real & reversible, NOT permanent "metabolic damage."
- **`PMID:33467243`** · **Longstrom/Campbell et al. 2020**, *JFMK* (`n=7` case series): post-comp recovery varies widely.
- **PRELIMINARY / CONFERENCE ABSTRACTS ONLY (verify full text before citing ANY numbers!):**
  - **`PMC12381988`** (`DOI:10.1080/15502783.2025.2550185`, `Da Silva, Trexler, Campbell et al. 2025`, *JISSN* 22 Suppl 2) — *"The effects of reverse dieting on mitigating weight regain after a caloric deficit: a preliminary analysis"*. **Conference abstract (`pubType: ['Abstract']`), NOT a full peer-reviewed RCT paper yet!** (XML timed out on 2026-12-21 — re-fetch or state qualitative finding only; **do NOT invent/copy `p=0.053` unless read verbatim!**)
  - **`PMC12381969`** (`DOI:10.1080/15502783.2025.2550189`, `Monahan, Trexler, Campbell et al. 2025`, *JISSN* 22 Suppl 2) — qualitative subjective preliminary analysis.
- **Mandatory editorial caveats (backlog line `3620`):** Never claim refeeds, diet breaks, or reverse dieting "reboot/fix" metabolism; frame their real value as glycogen, training quality, hunger control, and behavioral adherence — and explain the post-cut water + glycogen + food jump!

---

## 3. Exact Studio Pass, Validation & Final Handoff Docs

Execute the exact same Phase 1 + Phase 2 + non-16 GB Phase 3 pipeline from `prompt-03` §3 for **`GA-16` through `GA-20`**, ensuring:
- `mid` films (`GA-17`, `GA-19`, `GA-20`) use `platforms: ["instagram-reels", "youtube"]` (**NO `"youtube-shorts"`**); `short` films (`GA-16`, `GA-18`) use `["instagram-reels", "youtube-shorts"]`, pass `no-loop` and have **zero `abstract-run`**.
- Every source in `research/dossier.json` `sources[]` is cited in `claims[]`; `beatmap.json` includes `global_direction.sound_design`; `storyboard` beat gaps `<= 2.2 s`; `hook` first sentence `<= 3.0 s` (`<= 7–8` words); `direction.py` `0 warning(s)` (keep Tibi share `<= 45%` on calendar/data-led `GA-19` & `GA-20`!); zero boxes/pills/slide notations (`MGL-012`), zero clinical jargon (`MGL-013`), real SHA-256 hashes (`verdict: "in-progress"`), `studio.py formats <slug>` applied, `audio/generate_bed_and_sfx.py` (`ROOT = HERE.parents[4]`, `pinecone-ambient`, `bed_under_voice_db=22.0`).
- Append `GA-16`–`GA-20` to `projects/fitness/series-gym-advanced/series.json` (**total = `24` members:** 4 legacy + 10 `GA-01`–`GA-10` + 10 `GA-11`–`GA-20`).
- Run full `python3.12` validation sweep across all 10 new projects (`GA-11`–`GA-20`):
  - `validate-research.py`, `fitness.py dossier`, `beatmap.py validate`, `studio.py validate`, `studio.py script`, `studio.py direction` — **0 errors, 0 fixable warnings**.
  - `studio.py series validate fitness/gym-advanced`, `studio.py module validate fitness`, `workspace-governance.py`.
- Write **`projects/fitness/series-gym-advanced/RESEARCH-SUMMARY-GA11-GA20.md`** (master table, PMIDs, conference-abstract flags, rotation audit `GA-10 → GA-20`, custom SVG/prop gaps, 3D rig verification status) and **`projects/fitness/series-gym-advanced/HANDOFF-16GB-GA11-GA20.md`** (ready-to-paste 16 GB execution prompt for `voxcpm2`, Whisper, `sharp-teal` captions, `pinecone-ambient` mix, `frame-review`, `studio.py build`, `fitness-qa` + `media-critic`, human `G1`/`G3` sign-off).
- Do NOT overwrite `RESEARCH-SUMMARY.md` or `HANDOFF-16GB.md` (keep those cleanly scoped to `GA-01`–`GA-10`!).
- Check `git status -s` (zero stray scratch files inside repo).
