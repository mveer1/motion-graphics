# Motion Graphics Principles

The compact source of truth for reusable narrative, visual, audio, and quality principles learned from reviews, owner rulings, and verified retrospectives. Maintained by [`motion-graphics-learning`](../.claude/skills/motion-graphics-learning/SKILL.md).

Use these principles alongside the relevant phase playbook and pinned style template. Implementation procedures, commands, runtime quirks, and environment-specific constraints live in [`motion-graphics-technical-reference.md`](motion-graphics-technical-reference.md). Project-specific evidence remains in the original review and retrospective files.

## Index

1. [Hooks and narrative entry](#1-hooks-and-narrative-entry)
2. [Explanation and comprehension](#2-explanation-and-comprehension)
3. [Narration pace and visual rhythm](#3-narration-pace-and-visual-rhythm)
4. [Composition and variation](#4-composition-and-variation)
5. [Audio and endings](#5-audio-and-endings)
6. [Review and quality control](#6-review-and-quality-control)
7. [Learning at the system level](#7-learning-at-the-system-level)
8. [Format and scope](#8-format-and-scope)
9. [Accuracy and integrity](#9-accuracy-and-integrity)

## Maintenance contract

Keep entries short, actionable, and reusable. Preserve the `MGL-BEGIN` / `MGL-END` markers and existing IDs when editing. The fields below are sufficient; do not reintroduce long incident write-ups here.

Each entry contains: **Type**, **Rule**, **Applies when**, **Reason**, **Scope**, **Status**, **Confidence**, **Evidence count**, **First observed**, **Last reinforced**, **Evidence**, and optional **Related docs**. Evidence should identify the source report or ruling and the finding concisely (inline or as `  - ` bullets; new `media-critic` learning runs append `  - \`path\` — ...` bullets so duplicate citations are tracked automatically). Put detailed measurements, examples, commands, and debugging procedures in [`motion-graphics-technical-reference.md`](motion-graphics-technical-reference.md) or the relevant handbook.

---

## 1. Hooks and narrative entry

<!-- MGL-BEGIN MGL-001 -->
### MGL-001 — Present clear, question-led hook options before starting

- **Type:** Always
- **Rule:** Always make the hook understandable without prior context: resolve every noun, number, unit, and pronoun, and avoid dangling referents. Prefer a concrete question the film will answer; use a declarative hook only when it creates a clearer or stronger opening. Present multiple hook options to the human for selection before starting production. **Automate exception:** when the owner explicitly runs production with `automate=true` (`studio-orchestrator`), the agent still writes every hook option but picks one itself, recording the choice and its reasons in `qa/story-review.json` (`hook.chosen_why`) and `qa/production-report.md`.
- **Applies when:** Writing or selecting opening hooks across Motion Lab films (especially short, mid, or long explainers and technical films).
- **Reason:** A question creates a clear curiosity gap; ambiguity does not. Reviewing hook options up front ensures the opening angle is aligned before committing to production.
- **Scope:** Global
- **Status:** Validated
- **Confidence:** High
- **Evidence count:** 3 sources / 2 projects
- **First observed:** 2026-11-07
- **Last reinforced:** 2026-12-22
- **Evidence:** `feedback-clear-hook-scope-info-pace.md` — owner ruling rejecting an opening whose “both” and “one year” had no clear referents or units; `feedback-hooks-should-be-questions.md` — owner ruling that hooks should almost always be questions; owner review (2026-12-04) — require presenting hook options before starting; owner ruling (2026-12-22) — `automate=true` may select the hook itself if the choice is logged.
- **Related docs:** [`docs/personality-and-hooks.md`](personality-and-hooks.md), [`.claude/skills/story-writer/SKILL.md`](../.claude/skills/story-writer/SKILL.md)

<!-- MGL-END MGL-001 -->

## 2. Explanation and comprehension

<!-- MGL-BEGIN MGL-002 -->
### MGL-002 — Explain everything the viewer needs without crowding the screen

- **Type:** Always
- **Rule:** Every spoken or displayed concept, term, figure, chart, and drawn object must be identifiable and understandable. Add a definition, label, legend, rule, or source on screen whenever the narration does not explain it, while avoiding unnecessary information that crowds the screen.
- **Applies when:** Planning storyboards, cards, charts, diagrams, and visual metaphors.
- **Reason:** Both unexplained objects and overcrowded frames hurt comprehension. Show only the context needed to make the current beat clear.
- **Scope:** Global
- **Status:** Validated
- **Confidence:** High
- **Evidence count:** 2 reports / 2 projects
- **First observed:** 2026-11-07
- **Last reinforced:** 2026-12-11
- **Related docs:** [`docs/explanation-devices.md`](explanation-devices.md), [`.claude/skills/motion-graphics-designer/SKILL.md`](../.claude/skills/motion-graphics-designer/SKILL.md)
- **Evidence:**
  - `feedback-clear-hook-scope-info-pace.md` — owner ruling after 14 anonymous chips left viewers without enough information to understand the visual
  - owner review (2026-12-04) — clarify that explanations must not crowd the screen with unnecessary information.
  - `projects/fitness/chest-training-guide/qa/media-review/media-review.json` — target `projects/fitness/chest-training-guide/renders/landscape/final.mp4` (`fp:38363b27`); `MC-002`; source `F-01`; narration; 00:08–02:27; report observation: operational phrases (`near failure`, `rib serratus`, `split sets`, Smith rail difference, `lever-arm tension`, `scaled push-ups`, `hard sets`) went undefined in speech while visuals carried `r_perp` and `Chest sEMG`.

<!-- MGL-END MGL-002 -->

## 3. Narration pace and visual rhythm

<!-- MGL-BEGIN MGL-003 -->
### MGL-003 — Vary narration pace by scene purpose and use deliberate pauses

- **Type:** Always
- **Rule:** Set the pace and word density for each scene according to its narrative job, and build in deliberate pauses so ideas are easy to follow. Give turns, proofs, important numbers, and first explanations room to land; use faster delivery for recaps or familiar material.
- **Applies when:** Writing, directing, or synthesizing narration.
- **Reason:** A uniform speaking rate or nonstop delivery without pauses rushes important ideas, makes explanations difficult to understand, and flattens openings, explanations, and payoffs.
- **Scope:** Global
- **Status:** Validated
- **Confidence:** High
- **Evidence count:** 3 reports / 4 projects
- **First observed:** 2026-11-03
- **Last reinforced:** 2026-12-11
- **Related docs:** [`docs/style-templates.md`](style-templates.md), [`.claude/skills/voice-director/SKILL.md`](../.claude/skills/voice-director/SKILL.md)
- **Evidence:**
  - `review-top3-films-2026-11-03.md` — measured delivery exposed rushed scenes
  - `feedback-clear-hook-scope-info-pace.md` — owner ruling calling for deliberate per-scene pace variation
  - owner review (2026-12-04) — take deliberate pauses so the narration is not difficult to understand.
  - `projects/fitness/chest-training-guide/qa/media-review/media-review.json` — target `projects/fitness/chest-training-guide/renders/landscape/final.mp4` (`fp:38363b27`); `MC-003`; source `F-02`/`A-002`; cross_modal; 02:16–02:30; report observation: scene `s10` compressed three meta-analyses into 31 spoken words with a 0.0 s inter-sentence break at 144.375s (`cutoff. Push`).

<!-- MGL-END MGL-003 -->

<!-- MGL-BEGIN MGL-004 -->
### MGL-004 — Keep visuals responsive to the spoken story

- **Type:** Always
- **Rule:** Make visual events follow and clarify the narration. Do not leave a meaningful stretch of speech sitting on an unchanged or low-information frame; treat roughly 2–3 seconds without a meaningful visual event as a review trigger, not an excuse to add meaningless motion.
- **Applies when:** Authoring or reviewing any narrated composition, including closing and quote tails.
- **Reason:** Static stretches repeatedly appeared when visual timing was not checked against the actual audio. Motion should advance, clarify, or emphasize the idea being spoken.
- **Scope:** Global
- **Status:** Validated
- **Confidence:** High
- **Evidence count:** 3 sources / 5 projects
- **First observed:** 2026-11-02
- **Last reinforced:** 2026-11-28
- **Evidence:** `lessons-polya-recurrence-build.md`, `review-top3-films-2026-11-03.md`, and `project-lifting-faster-runner-pilot-2026-11-28.md` — repeated static holds under narration, including a frozen closing card.
- **Related docs:** [`docs/short-form-lessons.md`](short-form-lessons.md), [`.claude/skills/motion-graphics-designer/SKILL.md`](../.claude/skills/motion-graphics-designer/SKILL.md)

<!-- MGL-END MGL-004 -->

## 4. Composition and variation

<!-- MGL-BEGIN MGL-005 -->
### MGL-005 — Keep a consistent visual theme and do not avoid repetition

- **Type:** Prefer
- **Rule:** Maintain a cohesive visual theme across the video and do not artificially avoid repeating framing, motifs, or layouts. Let intentional repetition reinforce the theme, rhythm, or progression rather than forcing unnecessary layout changes.
- **Applies when:** Planning scene compositions and multi-scene or multi-minute storyboards.
- **Reason:** A consistent visual theme with purposeful repetition keeps the video unified and legible; avoiding repetition for its own sake can fragment the visual identity.
- **Scope:** Global
- **Status:** Validated
- **Confidence:** High
- **Evidence count:** 2 sources / 4 projects
- **First observed:** 2026-11-03
- **Last reinforced:** 2026-12-04
- **Evidence:** `review-top3-films-2026-11-03.md` and `project-lifting-faster-runner-pilot-2026-11-28.md` — layout repetition reviewed across technology, news, and fitness films; owner review (2026-12-04) — keep a consistent theme for the video and do not avoid repetition.
- **Related docs:** [`docs/shot-grammar.md`](shot-grammar.md), [`.claude/skills/motion-graphics-designer/SKILL.md`](../.claude/skills/motion-graphics-designer/SKILL.md)

<!-- MGL-END MGL-005 -->

<!-- MGL-BEGIN MGL-012 -->
### MGL-012 — Use bare, minimal overlay text and captions with no boxes, outlines, fills, or formal slide notations

- **Type:** Always
- **Rule:** For ALL videos and ALL text (overlay titles, callouts, pins, data labels, and burned-in captions): **no boxes, no outlines, no fills, no borders, no pills — pure text only.** Omit formal slide notations (`"EXERCISE 03 / 04"`, `"01 / 04"`, `"UPGRADE 1 · TIP"`), section tags, and boilerplate titles; keep on-screen text minimal so visuals carry the explanation. Use typographic scale, alignment, high-contrast ink, and subtle **ghosted background numbering** (such as the oversized translucent `"4"` on the 3D wall at `1:02` in `calf-training-ranked`) to orient viewers cleanly. For captions, highlight the currently spoken word in a colour that **contrasts clearly with the base caption ink** (WCAG AA on its backdrop) and **shares no meaning with the film's warning or error colour**; a complement of the accent (e.g., marigold `#FFB224` against cobalt `#2F56E0`) is the default, and a text-safe series accent is also allowed (e.g., `sharp-teal`). Place captions in empty backdrop space (bottom by default, or upper/open space when the lower band holds key visuals).
- **Applies when:** Designing ANY 2D/3D overlay text, pin, annotation, comparison chart, end card, or burned-in caption across all Motion Lab compositions.
- **Reason:** Boxes, outlines, fills, formal exercise counters, and tag pills flatten depth and produce a PowerPoint slideshow look. Bare minimal typography keeps frames cinematic and lets 3D anatomy and motion carry the story.
- **Scope:** Global
- **Status:** Validated
- **Confidence:** High
- **Evidence count:** 3 sources / 3 series
- **First observed:** 2026-12-04
- **Last reinforced:** 2026-12-22
- **Related docs:** [`docs/style-templates.md`](style-templates.md), [`docs/caption-design.md`](caption-design.md), [`specs/caption-presets.json`](../specs/caption-presets.json), [`.claude/skills/motion-graphics-designer/SKILL.md`](../.claude/skills/motion-graphics-designer/SKILL.md)
- **Evidence:**
  - Owner ruling on `projects/fitness/calf-training-ranked` (2026-12-04): remove enclosing boxes around on-screen text so typography sits unboxed in space.
  - Owner global ruling on `projects/fitness/series-gym-101` (2026-12-20): strict global ban on boxes, outlines, fills, formal `"exercise 03/04"` notations, titles, and tags across all text and captions; adopt minimal text, ghosted background numerals like `"4"` at `1:02` in `calf-training-ranked`, and bare captions highlighting the spoken word in a complementary color to the accent.
  - Owner ruling (2026-12-22): the highlight must contrast with the base caption ink and share no meaning with warning/error colours; a text-safe series accent is allowed (`series-gym-advanced` `sharp-teal`), and one colour must not double as highlight and floor/mistake graphics (`series-gym-exercises`).

<!-- MGL-END MGL-012 -->

## 5. Audio and endings

<!-- MGL-BEGIN MGL-006 -->
### MGL-006 — Make the ending feel magical and land with the final visual event

- **Type:** Prefer
- **Rule:** Craft the closing moment so the ending feels magical and memorable. Make the final sound accent reinforce the final visual event, and keep the background bed supporting the last frame rather than fading it to silence several seconds before the picture ends.
- **Applies when:** Choreographing the closing seconds and final mix of a narrated film.
- **Reason:** An early music fade or flat close makes the ending feel weak or disconnected; a cohesive, resonant audio-visual landing leaves a magical final impression.
- **Scope:** Global
- **Status:** Validated
- **Confidence:** Medium
- **Evidence count:** 1 source / 3 projects
- **First observed:** 2026-11-03
- **Last reinforced:** 2026-12-04
- **Evidence:** `review-top3-films-2026-11-03.md` — a live bed with a final thud and ring-out produced a stronger measured ending than a multi-second fade to zero; owner review (2026-12-04) — endings should feel magical.
- **Related docs:** [`.claude/skills/video-assembler/SKILL.md`](../.claude/skills/video-assembler/SKILL.md), [`.claude/skills/story-writer/references/lessons.md`](../.claude/skills/story-writer/references/lessons.md)

<!-- MGL-END MGL-006 -->

<!-- MGL-BEGIN MGL-011 -->
### MGL-011 — Refrain from loud background music under narration

- **Type:** Refrain
- **Rule:** Keep background music strictly understated and subordinate to spoken narration across all ongoing videos so it gently fills air without competing with the voice. Calibrate the **post-mux bed to sit `24–28 LU` below speech** (roughly `-40` to `-44 LUFS` in a `-16 LUFS` master; `bed_under_voice_db=22.0` pre-mux with `volume=0.6` in mux). Use louder music only during intentional non-narrated intros, transitions, or beat drops.
- **Applies when:** Mixing or calibrating background music (BGM) under spoken narration in any studio or legacy film, especially continuous explainers and series.
- **Reason:** Even an 18 dB post-mux bed can still feel prominent and distract beginners during dense spoken instruction. Keeping the bed 24–28 LU below speech preserves subtle warmth and momentum while keeping narration effortless and crystal clear.
- **Scope:** Global
- **Status:** Validated
- **Confidence:** High
- **Evidence count:** 2 reports / 8 projects
- **First observed:** 2026-12-04
- **Last reinforced:** 2026-12-21
- **Related docs:** [`docs/motion-graphics-technical-reference.md`](motion-graphics-technical-reference.md#mgt-006--measure-voice-music-and-effects-in-the-actual-mix), [`docs/reference-playbook.md`](reference-playbook.md), [`.claude/skills/bg-music/SKILL.md`](../.claude/skills/bg-music/SKILL.md)
- **Evidence:**
  - Owner ruling on `projects/fitness/calf-training-ranked` (2026-12-04): lower BGM under narration.
  - `projects/fitness/series-gym-101/series-learning.md` (2026-12-20): `/media-critic` forensics fixed `sinew_sound.py` `alimiter=limit=-6dB:level=disabled` (+6.0 dB auto-makeup bug) and `studio.py` `amix` 48 kHz stereo `normalize=0` + pure constant linear gain.
  - Owner ongoing ruling on `projects/fitness/series-gym-101` (2026-12-21): after reviewing the 18.4 LU post-mux mix, directed toning BGM down further across all ongoing videos (`24–28 LU` below speech post-mux, `bed_under_voice_db=22.0` default in `sinew_sound.py`).

<!-- MGL-END MGL-011 -->

<!-- MGL-BEGIN MGL-013 -->
### MGL-013 — Use plain, personal, beginner-friendly language instead of clinical muscle jargon

- **Type:** Always
- **Rule:** For beginner and introductory explainers (such as Gym 101), write narration that feels warm, personal (`"you"` / `"your"`), and simple to follow on first listen. Avoid clinical or medical muscle names and lab jargon (`gastrocnemius`, `soleus`, `rectus femoris`, `vasti`, `biarticular`, `pectoralis major`, `serratus anterior`, `rhomboids`, `electromyography`, `lumbar`, `hypertrophy`, `meta-analysis`, `supinated`); if a gym-common term is helpful, downplay it with everyday wording first (e.g., `"the big upper calf muscle"`, `"the deep lower calf"`, `"the middle thigh muscle"`, `"skin sensors"`, `"lower back"`, `"muscle growth"`). Match on-screen callouts/pins to the same simple wording and preserve exact factual accuracy.
- **Applies when:** Writing or revising narration scripts and labels for beginner, general-audience, or "101" educational videos.
- **Reason:** Viewers starting out in the gym tune out when narration sounds like an anatomy textbook or journal abstract. Plain, personal language builds confidence while keeping the science honest.
- **Scope:** Global (beginner / 101 explainers)
- **Status:** Validated
- **Confidence:** High
- **Evidence count:** 1 owner review / 8 projects
- **First observed:** 2026-12-21
- **Last reinforced:** 2026-12-21
- **Evidence:** Owner review of `projects/fitness/series-gym-101` (2026-12-21): narration should feel personal, simple, and free of complex medical muscle terminology; downplay clinical terms with everyday descriptions.
- **Related docs:** [`.claude/skills/story-writer/SKILL.md`](../.claude/skills/story-writer/SKILL.md), [`.claude/skills/fitness/SKILL.md`](../.claude/skills/fitness/SKILL.md)

<!-- MGL-END MGL-013 -->

## 6. Review and quality control

<!-- MGL-BEGIN MGL-007 -->
### MGL-007 — Inspect the rendered picture; automated QA is not visual approval

- **Type:** Always
- **Rule:** Inspect full-size rendered frames or contact sheets by eye at scene seams and key beats. Use automated checks to find likely problems, not to replace visual review.
- **Applies when:** Reviewing a first render, revised render, or final export.
- **Reason:** Automated checks miss collisions, occlusion, missing props, and unreadable text; they can also produce false positives. The rendered result is what the viewer sees.
- **Scope:** Global
- **Status:** Validated
- **Confidence:** High
- **Evidence count:** 4 reports / 5 projects
- **First observed:** 2026-11-02
- **Last reinforced:** 2026-12-11
- **Related docs:** [`docs/caption-design.md`](caption-design.md), [`.claude/skills/motion-director/SKILL.md`](../.claude/skills/motion-director/SKILL.md)
- **Evidence:**
  - `lessons-polya-recurrence-build.md`, `review-top3-films-2026-11-03.md`, and `project-3d-lower-body-2026-11-12.md` — frame inspection found visual defects missed by code and numeric checks.
  - `projects/fitness/chest-training-guide/qa/media-review/media-review.json` — target `projects/fitness/chest-training-guide/renders/landscape/final.mp4` (`fp:38363b27`); `MC-001`; source `V-013`; video; 00:27–01:30; report observation: automated `motion-qa` reported 0 objective failures before eye inspection surfaced 12 visual/seam defects (`V-001`–`V-012`, fixed before final rebuild) and G3 `rig3d-check` flagged upstream `barbell-bench-press` lockout reach (`V-013`).

<!-- MGL-END MGL-007 -->

## 7. Learning at the system level

<!-- MGL-BEGIN MGL-008 -->
### MGL-008 — Remember learnings and prevent repeat mistakes in the shared system

- **Type:** Always
- **Rule:** Always retain past learnings and check against them so previous mistakes are never repeated. When a defect is likely to recur, fix it in the relevant style template, shared component, runtime, or production rule—not only in the current film.
- **Applies when:** Starting new films or when reviews identify a repeated visual, pacing, audio, or compositional failure across projects.
- **Reason:** Forgetting past lessons or applying one-off patches lets the next project inherit the same defect. Remembering learnings and applying shared fixes prevents repeat mistakes and compounds quality.
- **Scope:** Global
- **Status:** Validated
- **Confidence:** High
- **Evidence count:** 1 source / 4 projects
- **First observed:** 2026-11-03
- **Last reinforced:** 2026-12-04
- **Evidence:** `feedback-refine-style-templates-not-videos.md` — owner ruling to fix repeated issues at the style-template level rather than patching individual films; owner review (2026-12-04) — always remember these learnings and ensure mistakes are not repeated.
- **Related docs:** [`docs/style-templates.md`](style-templates.md)

<!-- MGL-END MGL-008 -->

## 8. Format and scope

<!-- MGL-BEGIN MGL-009 -->
### MGL-009 — Scope topics properly and share a summary for human review before implementation

- **Type:** Always
- **Rule:** Do not compress multiple mechanisms or named studies, tournaments, or algorithms into a short reel (60 seconds or less) unless there is enough time to establish what they are, how they work, and why they matter—cut, split into a series, or use a longer format when the setup will not fit. Before starting implementation, give the human a proper summary of the planned video (scope, format, structure, and key beats) to check and approve. **Automate exception:** under an explicit owner `automate=true` run (`studio-orchestrator`), the agent records that summary in `qa/production-report.md` instead of waiting for approval.
- **Applies when:** Scoping topics, counting mechanisms or unfamiliar terms for short-form films, and before starting video implementation.
- **Reason:** A named study or mechanism often needs meaningful setup rather than late name-dropping, and a pre-implementation summary lets the human verify scope and direction before production effort is spent.
- **Scope:** Global
- **Status:** Validated
- **Confidence:** High
- **Evidence count:** 2 sources / 1 project
- **First observed:** 2026-11-07
- **Last reinforced:** 2026-12-22
- **Evidence:** `feedback-clear-hook-scope-info-pace.md` — owner ruling after the Axelrod tournament was compressed into the final 15 seconds of a 45-second reel without enough setup; owner review (2026-12-04) — provide a proper summary for human review before starting video implementation; owner ruling (2026-12-22) — `automate=true` records the summary instead of pausing.
- **Related docs:** [`docs/video-forms.md`](video-forms.md), [`.claude/skills/short-form/SKILL.md`](../.claude/skills/short-form/SKILL.md)

<!-- MGL-END MGL-009 -->

## 9. Accuracy and integrity

<!-- MGL-BEGIN MGL-010 -->
### MGL-010 — Never fabricate evidence or human approval

- **Type:** Never
- **Rule:** Never invent chart points, misattribute figures to a source, or record a human accuracy sign-off on behalf of an automated agent. Verify empirical claims against the correct primary source and keep human approval attributable to the actual reviewer.
- **Applies when:** Researching, scripting, charting, or passing scientific, factual, or anatomical review gates.
- **Reason:** Visual polish cannot compensate for fabricated evidence or false approval. These failures undermine the reliability of the entire film.
- **Scope:** Global
- **Status:** Validated
- **Confidence:** High
- **Evidence count:** 3 reports / 2 projects
- **First observed:** 2026-11-08
- **Last reinforced:** 2026-12-11
- **Related docs:** [`.claude/skills/fitness/SKILL.md`](../.claude/skills/fitness/SKILL.md)
- **Evidence:**
  - `project-sinew-fitness-brand.md` — review found an invented chart point and incorrect study attribution
  - `project-fitness-studio-upgrade-2026-11-13.md` — owner ruling that designated accuracy gates require a named human sign-off.
  - `projects/fitness/chest-training-guide/qa/media-review/media-review.json` — target `projects/fitness/chest-training-guide/renders/landscape/final.mp4` (`fp:38363b27`); `MC-004`; source `F-03`/`F-08`; narration; 00:32–02:30; report observation: spoken shorthand merged barbell-only and dumbbell EMG trials (`s3`) and implied both push-up trials measured chest hypertrophy when only Kikuchi 2017 measured growth (`s8`).

<!-- MGL-END MGL-010 -->

---

## Detailed handbooks

Use the specialist documents for implementation detail rather than expanding this principles file:

| Document | Owns | Status note |
|---|---|---|
| [`docs/shot-grammar.md`](shot-grammar.md) | Composition archetypes, shot sizes, camera moves, transitions, and direction checks | Techniques marked `experimental` pending render-host verification |
| [`docs/explanation-devices.md`](explanation-devices.md) | Narrator-job to visual-device mapping and explanation constraints | Marked `experimental`; unverified on full M2 renders |
| [`docs/personality-and-hooks.md`](personality-and-hooks.md) | Narrative personalities, hook directions, visual hooks, and endings | Spec-backed (`specs/personalities.json`, `specs/hook-formulas.json`) |
| [`docs/short-form-lessons.md`](short-form-lessons.md) | Short-form craft lessons, measurements, and format limits | Historical adoption notes & uncalibrated thresholds |
| [`docs/social-media-skills-lessons.md`](social-media-skills-lessons.md) | Packaging, hook/cut tests, analytics, and open experiments | Unrendered/uncalibrated rules evaluated via future reviews |
| [`docs/style-templates.md`](style-templates.md) | Visual-job templates, pacing budgets, and template refinement | Template versions carry their own revision logs |
| [`docs/caption-design.md`](caption-design.md) | Word-timed caption presets, lanes, text floors, and contrast | Linked from `specs/caption-presets.json` |
| [`docs/reference-playbook.md`](reference-playbook.md) | Measured techniques and precedent moments from external reference videos | Generated from `catalogue/data/references/` |
| [`.claude/skills/story-writer/references/lessons.md`](../.claude/skills/story-writer/references/lessons.md) | Story-writing retrospective log and open narrative experiments | Phase-2 narrative/pacing retro archive |

For implementation-specific constraints and known runtime/tool pitfalls, see [`motion-graphics-technical-reference.md`](motion-graphics-technical-reference.md).
