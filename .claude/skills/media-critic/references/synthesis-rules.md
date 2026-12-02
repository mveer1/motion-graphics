# Synthesis and Conflict-Resolution Rules

## 1. What counts as a duplicate?

Two specialist findings may be merged only when all of the following are substantially true:

- They refer to the same underlying event or root cause.
- Their time/scene/beat references are compatible.
- The audience impact is materially the same or one impact contains the other.
- The recommended corrective action is shared or can be stated as one coordinated action.

Similarity of wording or proximity in time is not sufficient.

## 2. Preserve the source chain

For every merged finding:

- Preserve each original specialist name, finding ID and dimension ID.
- Preserve timestamps and scene/section/beat references when supplied.
- Do not rewrite a source observation so it claims more than the specialist established.
- Distinguish direct specialist evidence from the orchestrator's synthesis.
- When merging, write a concise combined observation and impact, then cite each supporting specialist finding.

Use a new media finding ID (for example, `MC-001`) for the merged issue. Never reuse or overwrite a specialist finding ID.

## 3. When to keep findings separate

Keep findings separate when:

- One is a voice/mix defect and the other is a conceptual explanation defect.
- One is a composition defect and the other is a story-structure defect.
- They occur at the same timestamp but have different causes or fixes.
- One specialist flags an audio execution problem while another flags incorrect word choice.
- Their severities differ for defensible domain-specific reasons and merging would obscure the distinction.

A single scene can legitimately have multiple unrelated issues.

## 4. Cross-modal issue criteria

A cross-modal finding is justified when at least two modalities interact in a way that changes the viewer's experience. Examples:

- Narration says “three steps” while the visible sequence clearly shows four.
- Spoken explanation describes tendon loading while the animation depicts a different structure or movement.
- A sound effect implies impact/completion, but the visible action does not show the corresponding event.
- Music masks the exact word that distinguishes the diagram's two states.
- Visual timing and narration timing create an apparent causal reversal.

Do not call these cross-modal:

- A weak script and a weak design that merely happen in the same section.
- An audio mix issue and a visual transition issue with no meaningful interaction.
- A visual dwell concern inferred solely from a narration critic's conceptual pacing judgment.

## 5. Conflict handling

When specialists disagree:

1. Compare the evidence type and whether it refers to the same render/version.
2. Compare time ranges, scene references and the exact observation.
3. Prefer direct inspected evidence over inference, and current render evidence over stale project intent for claims about what the viewer receives.
4. Respect domain authority. Audio critic owns acoustic execution; narration critic owns wording/logic; video critic owns visual execution.
5. If disagreement remains, record the conflict as unresolved. Lower confidence and identify the targeted inspection needed.

Never settle a dispute by averaging scores, counting critics or selecting the most severe label automatically.

## 6. Severity and priority

Specialist severity is retained as the underlying assessment. Orchestrator priority is a separate action-order label:

| Priority | Meaning | Typical severity mapping |
|---|---|---|
| P0 | Release blocker | Confirmed critical |
| P1 | High audience harm | Major, or a confirmed multi-domain issue with major impact |
| P2 | Medium improvement | Moderate |
| P3 | Polish | Polish |

The mapping is a guide, not a mechanical one-to-one rule. A major issue may be P2 when it is tightly localized and does not materially affect the intended outcome; justify any deviation. A cross-modal issue may be P1 when its combined effect creates a major contradiction, but do not upgrade solely because two critics mention it.

## 7. Root cause categories

Use one:

- `visual`
- `audio`
- `narration`
- `synchronization`
- `cross_modal`
- `shared_or_uncertain`
- `workflow_or_pipeline`

Use `shared_or_uncertain` when the evidence identifies a problem but does not establish its source. Do not invent a component/file owner.

## 8. Composite scores

By default, publish the three domain scores separately. Do not compute an overall score from 35% visual + 25% audio + 40% narration or any other invented weighting.

Only calculate a composite score when the user explicitly supplies the weights or explicitly chooses weights after being shown that they are assumptions. The result must:

- identify that it is user-weighted;
- show all domain weights and source domain scores;
- define what happens when a domain is missing (normally no composite score);
- avoid presenting the composite as an objective or universal quality measure.

## 9. Confidence policy

Use high confidence only when the target is current, all required specialist domains are complete, coverage is adequate for the content length/complexity and evidence for the important findings is direct. Partial/blocked reports, stale assets, uncertain transcripts, uninspected sound or sparse frame samples should lower confidence and be stated explicitly.
