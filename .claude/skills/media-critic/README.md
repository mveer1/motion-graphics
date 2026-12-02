# media-critic

A domain-orchestration skill for comprehensive video and media-project review. It delegates independent analysis to `video-critic`, `audio-critic` and `narration-critic`, then reconciles their evidence into one prioritized report.

## What it does

- Resolves one canonical target and review version.
- Delegates independent specialist reviews.
- Validates specialist scope, evidence, status and score integrity.
- Checks visual/audio/narrative interactions and contradictions.
- Deduplicates overlapping findings without losing source IDs.
- Produces a single release verdict and ranked fix order.

## What it deliberately does not do

- It is not a fourth scoring rubric.
- It does not average the three specialist scores.
- It does not replace missing specialist work with guesses.
- It does not render, regenerate audio or modify a project during review.
- It does not predict virality, views or retention.

## Dependencies

Install or otherwise make available all three specialist skills:

- `video-critic`
- `audio-critic`
- `narration-critic`

For Claude Code, the expected skill folders are:

```text
.claude/skills/
├── media-critic/
├── video-critic/
├── audio-critic/
└── narration-critic/
```

The package itself installs to `.claude/skills/media-critic/`. The sibling skills are separate dependencies and are not bundled into this ZIP to avoid shipping stale duplicate copies of their rubrics and schemas.

## Installation

1. Extract the package.
2. Copy the `media-critic/` folder into `.claude/skills/`.
3. Confirm that the three specialist skills are also installed and discoverable.
4. Use a comprehensive prompt such as: `Review this video end-to-end using media-critic. Be strict and prioritize fixes by audience impact.`

If the runtime does not support subagent delegation, the skill permits sequential direct invocation of each specialist workflow. It must report the actual execution mode.

## Output artifacts

When the environment supports file creation, the recommended set is:

- `media-review.md`
- `media-review.json`
- `video-review.json`
- `audio-review.json`
- `narration-review.json`

The three specialist reports should be preserved unchanged. The media report is the synthesis layer and references their report paths.

## Score policy

Visual, audio and narration scores remain separate because they use different domain rubrics. There is no default composite score. A composite may be calculated only when the user explicitly supplies the domain weights and requests one; the weights and formula must be shown.

## Package structure

```text
media-critic/
├── SKILL.md
├── README.md
├── references/
│   ├── delegation-contract.md
│   ├── orchestration-protocol.md
│   ├── specialist-map.md
│   ├── synthesis-rules.md
│   └── result-contract.md
├── schemas/
│   └── media-review.schema.json
├── package-manifest.json
└── examples/
    └── media-review.example.json
```
