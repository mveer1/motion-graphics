# audio-critic skill package

A specialist Motion Lab skill for judging the **audible execution** of rendered videos and Motion Lab projects. It is designed for Claude Code and portable to Gemini/Antigravity or other agents that can inspect repository files, run shell tools and (for subjective review) perceive audio.

## Install

Copy the `audio-critic/` directory to:

```text
.claude/skills/audio-critic/
```

Package structure:

```text
audio-critic/
├── SKILL.md
├── README.md
├── references/
│   ├── acoustic-rubric.md
│   ├── inspection-protocol.md
│   ├── report-template.md
│   └── result-contract.md
├── schemas/
│   └── audio-review.schema.json
└── examples/
    └── audio-review.example.json
```

## Scope boundaries

- `video-critic`: what the viewer sees — visual direction, animation, composition, camera, transitions and visual sync counterpart.
- `audio-critic`: what the viewer hears — voice acoustics/delivery, pronunciation execution, music, SFX, mix, loudness, continuity and audible sync.
- `narration-critic`: what the speaker communicates — context, structure, explanation, teaching clarity, conceptual pacing, argument and payoff.
- `media-critic`: orchestration and consolidated review.

Delivery pace versus conceptual pace is deliberately separated. Audio critic measures and listens to how the voice is delivered; narration critic judges whether ideas arrive in a comprehensible order and at a manageable cognitive rate.

## Tools

The skill uses available local tools where installed:
- FFprobe for stream and format metadata;
- FFmpeg for audio extraction, loudness/peak analysis, statistics and targeted segments;
- Earshot for supported acoustic diagnostics;
- existing project stems, timelines and word timings;
- direct audio listening by an audio-capable model/agent.

No tool is assumed to exist. If the agent cannot hear audio, it must return a partial review and leave listening-dependent criteria unscored. A transcript or waveform does not prove voice naturalness, pronunciation quality or perceptual balance.

## No-render default

The skill does not run TTS, render, build, remux or regenerate a project by default. It reuses final mixes, stems and cached analysis. Temporary diagnostic extracts belong under `/tmp/audio-critic/`, not tracked project folders.
