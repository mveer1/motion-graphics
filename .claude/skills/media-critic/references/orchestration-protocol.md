# Orchestration Protocol

## 1. Target identity

Choose one canonical target before delegation. Prefer the exact rendered file currently being reviewed, with the associated project path as context. Record whether the render is current, stale or unknown. A project directory and a rendered MP4 are related targets, not interchangeable evidence sources.

Target identity has four parts:

1. Path/slug.
2. Artifact type.
3. Version/freshness or an available fingerprint.
4. Duration and technical metadata when relevant.

If specialists report different path/version identities, stop cross-domain merging until the mismatch is resolved or explicitly caveated.

## 2. Shared context

Project intent changes what counts as good. Use the actual brief and root/project instructions for audience, platform, format, purpose, tone and constraints. Missing optional context should not block a review. State assumptions and lower confidence when those assumptions materially affect judgment.

For Motion Lab, respect repository instructions and lifecycle ownership. In particular, do not let the review mutate canonical source or generated outputs.

## 3. Run specialists independently

Run all three specialists, preferably in parallel. Their scopes and tool requirements differ. The audio reviewer must not infer sound quality from a waveform alone; the video reviewer must not infer motion from a single still; the narration reviewer must not treat an authored script as proof of delivered wording.

Collect the complete specialist objects. Avoid asking only for prose summaries because synthesis needs evidence, timestamps, dimension IDs, coverage and uncertainty.

## 4. Validate and normalize

Do not normalize away useful differences in specialist schema. Retain the original reports. For the synthesis layer, normalize only:

- specialist status;
- score and confidence;
- applicable weight;
- overall specialist status;
- finding IDs and severity;
- time/scene/section/beat references;
- recommendations and likely owner;
- evidence/coverage limitations.

Check score arithmetic against each critic's own weights. If the score is inconsistent, seek correction or flag the discrepancy. Do not recalculate a specialist score using another critic's rubric.

## 5. Reconcile across modalities

Construct a shared timeline from actual time references. Map findings to scenes/beats only where IDs or timing evidence support the mapping. Use a tolerance for near-equal timestamps only when the timeline/frame boundaries or segment references make that justified; there is no universal “close enough” window.

Reconciliation questions:

- Do the narration, visible labels and animation describe the same number, term, sequence and causal relationship?
- Does the voice explain what the visual actually depicts?
- Does the visual provide enough support for a difficult spoken concept?
- Does music or SFX obscure or contradict a significant spoken or visible event?
- Does an audio cue align with the event it implies?
- Do all three modalities build toward the same hook, emotional beat and payoff?

Only write a cross-modal finding when there is a concrete interaction, not merely coincident weaknesses.

## 6. Synthesize without erasing provenance

Each consolidated finding must list its source specialist finding IDs and dimensions. A finding supported by multiple domains should preserve all source references. Keep original IDs unchanged.

If two specialists describe one root cause but propose different remedies, retain both remedies or explain why one is primary. If they describe different root causes, keep the findings separate.

## 7. Verdict and confidence

The overall verdict is not an average. It reflects the most consequential confirmed issue and the intended use of the piece. A single critical failure can determine the release verdict even if the other domain scores are high.

Confidence is constrained by actual inspection coverage, target freshness and the weakest material dependency. Missing listening, missing motion-sequence inspection or unverified spoken wording cannot be covered up by a high specialist score elsewhere.

## 8. Action plan

Convert findings into a short fix sequence:

1. P0 blockers first.
2. P1 structural/comprehension/intelligibility problems next.
3. P2 quality improvements after foundational issues.
4. P3 polish last.

Group tasks by dependency. For example, fix a narration structure before fine-tuning the scene timings that implement it; fix a diagram's causal model before polishing its motion; resolve a spoken-term decision before final pronunciation and mix passes.

Do not prescribe a full re-render when no change is requested. The standard output is an assessment and a plan, not an executed edit.
