# video-critic skill package

A visual-only Motion Lab critic designed for Claude Code and portable to other agent environments that can inspect repository files and images.

## Install

Copy the `video-critic/` directory to:

```text
.claude/skills/video-critic/
```

The package is self-contained:

```text
video-critic/
├── SKILL.md
├── README.md
├── references/
│   ├── inspection-protocol.md
│   ├── visual-rubric.md
│   ├── report-template.md
│   └── result-contract.md
├── schemas/
│   └── video-review.schema.json
└── examples/
```

## Agent compatibility

The package uses the standard Markdown `SKILL.md` frontmatter convention and shell commands. It does not require a Claude-only API. In Gemini/Antigravity or another IDE agent, expose the same folder as an agent skill/instruction resource and make sure the agent has:

- repository file read/search;
- terminal/shell execution;
- a way to inspect image files/contact sheets;
- ideally FFmpeg/FFprobe, HyperFrames and Playwright/frame-review.

If one tool is missing, the skill requires the reviewer to report the limitation and use the remaining evidence. It must not invent command results.

## Relationship to the critic family

- `video-critic`: visual execution only.
- `audio-critic`: acoustic execution only.
- `narration-critic`: script, context, comprehension and narrative delivery.
- `media-critic`: invokes the three specialists and consolidates their findings.

`video-critic` does not score narration or audio quality. It may use transcript/timing metadata only to understand which visual is intended to accompany a spoken beat.

## No-render default

The skill does not run a project build, TTS, render, image generation or full regeneration. It prefers current rendered output, cached QA and snapshots. Any browser/snapshot work must respect Motion Lab's host lock and one-heavy-job policy.
