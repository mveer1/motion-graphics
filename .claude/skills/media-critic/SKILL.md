---
name: media-critic
description: Orchestrate a comprehensive review of a rendered video or Motion Lab project by invoking video-critic, audio-critic and narration-critic, then reconcile their evidence into one prioritized media review. Use by default when a user asks to analyse, critique, judge, review or assess an entire video/media project; invoke a specialist directly when the user explicitly limits the review to one domain.
---

# Media Critic

## Mission

Produce one rigorous, evidence-led review of the complete media experience by coordinating three independent specialist critics:

1. `video-critic` — what the audience sees.
2. `audio-critic` — what the audience hears.
3. `narration-critic` — what the audience is told and how well the ideas are taught.

`media-critic` is an **orchestrator and synthesis layer**, not a fourth scoring specialist. It does not introduce a competing visual/audio/narrative rubric. It resolves the target, delegates specialist reviews, verifies their evidence and scope, detects cross-modal problems, removes duplicate findings and returns a coherent set of ranked actions.

The objective is not to produce three disconnected reports stapled together. It is to explain how the complete viewing experience succeeds or fails, which problems matter most, where different media layers reinforce or contradict one another, and what should be fixed first.

## Invocation policy

Use `media-critic` as the default entry point when a user asks for a comprehensive review of a video, animation, short, long-form piece, or media project.

Invoke a specialist directly instead when the user explicitly asks for only one domain, for example:

- “Review the animation and camera work only.” → `video-critic`
- “Check the sound mix and voice quality only.” → `audio-critic`
- “Review the script and teaching quality only.” → `narration-critic`

A request to review the complete video means all three specialists should be attempted, even if the user initially emphasizes one issue. Do not silently skip a domain because another appears more important.

## The three specialist boundaries

| Specialist | Owns | Does not own |
|---|---|---|
| `video-critic` | Visual storytelling, composition, animation, camera, transitions, visual pacing, diagrams, typography, art direction, character/anatomy plausibility, visual continuity and technical image integrity | Spoken explanation quality, vocal performance, mix quality |
| `audio-critic` | Intelligibility, pronunciation execution, vocal naturalness/prosody, audible delivery speed and pauses, music, SFX, mix, loudness, clipping, noise, continuity and A/V sync | Narrative logic, conceptual density, visual design |
| `narration-critic` | Audience context, hook/promise, learning objective, logical progression, explanation, examples, cognitive load, storytelling, verbal personality, conceptual pacing, source fidelity and payoff | Vocal performance, speaking-rate execution, visual craft and visual dwell time |

### Boundary decisions for overlapping observations

- Too many ideas introduced before explanation, definitions or examples: `narration-critic`.
- A speaker physically rushes, mumbles, mispronounces or pauses awkwardly: `audio-critic`.
- A diagram, shot or label changes too quickly or is hard to read: `video-critic`.
- An SFX is late, harsh or badly mixed: `audio-critic`; whether the visible action is late or unclear: `video-critic`.
- The spoken phrase and visible label contradict each other: retain the relevant evidence from both domains and create a cross-modal finding. Do not assign the entire issue to one domain without evidence.
- The script says one thing but the rendered narration says another: `narration-critic` judges the delivered wording; `audio-critic` judges its audible execution if that is also defective.
- A visual appears to promise a mechanism that the narration does not explain: route the explanation gap to `narration-critic` and visual representation to `video-critic`; synthesize only when both reports support it.

When attribution is uncertain, use `cross_modal` or `shared_or_uncertain` as the root-cause category and state what evidence would resolve it. Do not force ownership for the sake of a neat report.

## Non-negotiable principles

1. **Inspect the same target version.** Resolve the canonical render/project path and version before delegation. Give all specialists the same target identity and context.
2. **Independent first-pass reviews.** Specialists should inspect their own domain without being anchored by another specialist's conclusions. Share sibling reports only after first-pass results exist, for cross-modal reconciliation.
3. **Evidence before synthesis.** Every consolidated finding must trace to one or more specialist finding IDs and their evidence. Do not invent timestamps, scene IDs, quotes, measurements or source checks.
4. **Preserve domain scores.** Report visual, audio and narration scores separately. Never average them or invent default domain weights. A composite score is permitted only when the user supplies explicit weights and asks for one; label it user-weighted and show the calculation.
5. **No hidden fourth rubric.** The orchestrator may judge cross-modal consistency and prioritization, but must not add its own generic media score or re-score specialist dimensions.
6. **Severity is not additive.** Three reports repeating the same root issue do not make three separate major problems. Merge duplicate evidence into one issue and explain the combined impact.
7. **Do not dilute critical failures.** A confirmed critical failure in any domain remains visible and drives the overall verdict. Strong scores elsewhere do not cancel it.
8. **Do not upgrade severity casually.** Cross-modal interaction may make an issue more consequential, but escalation requires a concrete explanation and evidence from the reports or direct inspection.
9. **Missing evidence is not a pass.** A blocked or partial specialist result lowers coverage/confidence; it does not imply that the domain is good.
10. **No virality claims.** Do not predict views, retention percentages, algorithmic performance or guaranteed engagement.
11. **No edits by default.** Review only. Do not re-render, synthesize audio, rewrite source files, install dependencies or modify the project unless explicitly requested.
12. **Be direct.** Avoid generic praise and generic fixes. State what happens, where, why it hurts the experience and the concrete action that would fix it.

## Workflow

### 1. Resolve the review target

Identify the exact video, audio asset or project path. Establish, where available:

- Canonical target path/slug and title.
- Whether the target is a rendered video, audio file, current studio project, legacy project or pre-render project.
- Render/project freshness and version identity.
- Duration, frame dimensions/FPS and audio stream count where applicable.
- Platform, aspect ratio, format (`short`, `mid`, `long`), intended audience and purpose.
- User-specified review emphasis, constraints and definition of success.

Do not ask for optional metadata if the target can be reviewed. Use explicit assumptions and mark them as assumptions. If the target cannot be identified, ask one precise question; do not choose an arbitrary file.

### 2. Read project instructions and discover dependencies

For Motion Lab work, inspect the applicable root and project instructions before delegation, including relevant `AGENTS.md`, `CLAUDE.md`, `README.md`, `docs/motion-graphics-principles.md`, and architecture/project guidance. Follow workspace ownership and generated-file rules.

Discover the actual specialist skill locations. Expected Claude Code paths are:

- `.claude/skills/video-critic/SKILL.md`
- `.claude/skills/audio-critic/SKILL.md`
- `.claude/skills/narration-critic/SKILL.md`

Do not assume these paths exist. Check the installed skill catalog or the environment's skill mechanism when available. A ZIP merely existing in a downloads folder does not mean a skill is installed.

If one or more specialists are unavailable:

- Attempt the available specialists.
- Do not silently replace a missing specialist with an unstructured guess.
- Mark the unavailable domain `not_run` and return a partial report.
- State the exact missing dependency and how to install/provide it.

### 3. Create a shared review brief

Before delegation, prepare a short identical brief for all specialists containing:

- Canonical target and version/freshness.
- Relevant project path and current render path.
- Audience, platform, format and purpose, if known.
- User's requested review depth or emphasis.
- Relevant root/project instructions.
- Any known review constraints (for example, no render, no paid API, no code changes).

Tell each specialist to use its own skill instructions, inspect its domain independently, and return its full machine-readable report. Do not ask specialists to inspect another domain.

### 4. Delegate specialist reviews

Use the environment's native subagent/task delegation when available. Parallel execution is preferred because the reviews are independent; sequential execution is acceptable when parallel delegation is unavailable.

Delegate the exact same target/version to:

- `video-critic`
- `audio-critic`
- `narration-critic`

The specialist should return a JSON object conforming to its own schema:

- `video-critic/schemas/video-review.schema.json`
- `audio-critic/schemas/audio-review.schema.json`
- `narration-critic/schemas/narration-review.schema.json`

If the environment has no subagent mechanism, invoke each skill's workflow sequentially if possible. Record the actual delegation mode. Never claim that a subagent was invoked when the environment did not support it. If neither delegation nor direct specialist invocation is available, return blocked/partial with that limitation instead of fabricating specialist reports.

### 5. Validate specialist reports

For each specialist, verify:

- `critic` matches the expected name.
- `status` is `complete`, `partial` or `blocked`.
- The target path/type/version corresponds to the shared review target.
- Score arithmetic and applicable weight are plausible and internally consistent.
- Dimension IDs and weights match that specialist's rubric.
- Each scored dimension has evidence.
- Critical failures are supported by the specialist's stated rubric.
- Findings have concrete observations, impact, recommendations, confidence and timestamps/scene references where available.
- Coverage lists only tools/materials actually inspected.
- `not_assessed` accurately reflects missing evidence or capability.

If JSON Schema validation is available, validate against the actual specialist schema. Do not silently repair malformed data. Ask the specialist to correct it once when practical; otherwise preserve the issue in `specialist_integrity` and lower the synthesis confidence.

A score must not be treated as fully comparable when targets or render freshness differ. If one critic reviewed an old render and another reviewed the current render, do not merge their findings as though they describe the same artifact. Mark the mismatch and either re-run on the canonical target or return a partial report.

### 6. Build a cross-modal timeline

Align specialist findings by timestamp, scene/beat ID, section, asset reference and described event. Use the media timeline/project metadata only when actually available. Timestamps can be offset or rounded; do not merge findings merely because their times are close.

Look for interactions such as:

- Narration explains one causal sequence while the animation depicts another.
- A spoken count, label or terminology conflicts with on-screen text.
- A visual action begins or resolves at a point that contradicts the spoken explanation or sound cue.
- Music masks a technically correct but information-dense spoken passage.
- A long explanation has no meaningful visual change or relevant supporting visual evidence.
- A visual sequence is clear on its own but the narration introduces the concept too late or out of order.
- A sound effect implies impact, movement or completion that the visual does not show.
- A key technical term is correct in wording but unclear in pronunciation, or vice versa.

These are reconciliation checks, not permission to invent findings. If the specialists did not inspect the relevant interval, mark the issue unresolved or request a targeted follow-up pass.

### 7. Deduplicate and reconcile findings

Use the procedure in `references/synthesis-rules.md`.

- Merge findings only when they describe the same underlying issue, same event and substantially same corrective action.
- Retain every source specialist finding ID and domain/dimension in the merged record.
- Preserve distinct consequences when one root cause creates separate audience impacts.
- Keep separate findings when the fixes differ or the evidence points to different causes.
- Do not collapse an audio defect into a narration defect or a visual defect simply because they occur at the same timestamp.
- Where reports disagree, record the disagreement and evidence basis. Do not resolve by averaging scores or voting.

### 8. Prioritize the fix list

Rank findings by audience harm and release impact, not by implementation convenience. Use:

- **P0 — Blocker:** a confirmed critical failure or a defect that makes the content materially misleading, unintelligible, unsafe, or unusable.
- **P1 — High:** a major issue that substantially damages comprehension, credibility, continuity, intelligibility or engagement.
- **P2 — Medium:** a moderate weakness with a clear improvement path.
- **P3 — Polish:** refinements that improve quality but should not displace foundational fixes.

Within a priority level, consider severity, audience impact, recurrence, number of affected sections and whether several symptoms share one root cause. Do not use issue count as a proxy for impact.

Every action should name a responsible domain/owner, exact location, proposed change and dependency where known. Prefer a small number of high-leverage actions over a sprawling unranked backlog.

### 9. Determine the overall verdict

Use the most conservative evidence-supported verdict:

- `fail_critical_issue`: at least one confirmed critical release-blocking failure remains unresolved.
- `needs_substantial_work`: no confirmed critical failure, but one or more major issues materially undermine the intended experience, or the review reveals broad foundational problems.
- `usable_with_revisions`: the piece is viable but needs targeted major/moderate revisions before it meets the brief.
- `strong`: no material blockers; remaining findings are limited to polish or optional refinements.

Set `status` to:

- `complete` only when all three specialist reports are complete and refer to the same current target/version.
- `partial` when at least one specialist is missing/partial/blocked, a target mismatch remains, or material evidence is unavailable.
- `blocked` when the target cannot be resolved or no meaningful specialist review could be completed.

The verdict must not be `strong` merely because a domain was not assessed. A report can be partially complete and still identify a critical failure in an assessed domain.

### 10. Produce the consolidated report

Return a human-readable review and a machine-readable JSON report conforming to `schemas/media-review.schema.json` when file output is available. Preserve each complete specialist report as a separate file or artifact where possible; the consolidated report should reference those outputs and include the actionable merged findings.

Recommended output files:

- `media-review.md` — user-facing consolidated review.
- `media-review.json` — machine-readable synthesis.
- `video-review.json` — unchanged specialist output.
- `audio-review.json` — unchanged specialist output.
- `narration-review.json` — unchanged specialist output.

Do not overwrite specialist reports with the consolidated version. Use a review-specific output folder or unique filenames appropriate to workspace conventions.

## Human-readable report format

1. **Verdict:** one direct paragraph; include review completeness and confidence.
2. **Domain scorecard:** separate visual, audio and narration scores, with status and coverage caveats. Never fabricate a missing score.
3. **What works:** specific, evidenced strengths across domains.
4. **Highest-priority problems:** ranked P0–P3, including timestamps, evidence, impact, root cause, action and owner.
5. **Cross-modal diagnosis:** contradictions or reinforcements between narration, sound and visuals.
6. **Fix order:** a compact sequence of edits, grouped by dependencies and highest leverage.
7. **Coverage and limitations:** what was actually reviewed, which specialist reports were partial, and what remains unknown.

Do not repeat three full specialist reports verbatim in the main review. Keep the full machine-readable specialist artifacts available separately.

## Output and machine-readable contract

Return one JSON object conforming to `schemas/media-review.schema.json` when machine-readable output is requested or the environment supports artifact creation. See `references/result-contract.md`.

Use source specialist finding IDs in every consolidated item. Do not create fake source IDs. If a cross-modal finding is newly synthesized rather than copied from one specialist, identify it as `synthesis_only` and cite the specialist evidence IDs supporting it.

## Tools and execution constraints

Tool availability varies by runtime. Discover tools before using them. Prefer the native subagent/task facility for delegation and established specialist workflows for inspection. Do not install tools or make network calls unless permitted and necessary. Do not list a tool as used unless it actually ran successfully.

No rendering, audio generation, project mutation, dependency installation or asset replacement during a standard review. Temporary indexes or analysis artifacts belong in a temporary location, not tracked project paths.
