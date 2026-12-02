# narration-critic skill package

A specialist Motion Lab skill for judging **the quality of the ideas and teaching carried by narration**: audience context, hook, logical progression, explanation, comprehension, examples, storytelling, verbal personality, conceptual pacing, source fidelity and payoff.

Designed for Claude Code and portable to Gemini/Antigravity or other agents that can inspect project files and transcripts. A rendered-content review requires a trustworthy record of the delivered words; a script-stage review is explicitly labeled as such.

## Install

Copy the `narration-critic/` directory to:

```text
.claude/skills/narration-critic/
```

## Package contents

```text
narration-critic/
├── SKILL.md
├── README.md
├── references/
│   ├── teaching-rubric.md
│   ├── inspection-protocol.md
│   ├── report-template.md
│   └── result-contract.md
├── schemas/
│   └── narration-review.schema.json
└── examples/
    └── narration-review.example.json
```

## Specialist boundaries

- `video-critic`: what the viewer sees — visual storytelling, composition, camera, animation, transitions, visual timing and visual clarity.
- `audio-critic`: what the viewer hears — vocal delivery, pronunciation execution, voice acoustics, music, SFX, mix, loudness and audible timing.
- `narration-critic`: what the speaker communicates — context, hook, structure, teaching clarity, examples, conceptual pacing, story, source fidelity and payoff.
- `media-critic`: invokes the specialists, reconciles overlapping issues and produces the consolidated review.

The critical distinction is **conceptual pace vs. speech delivery**. Narration critic judges the rate and order at which ideas are introduced and explained. Audio critic judges how quickly and naturally the voice physically speaks. Narration critic also does not score shot duration or visual dwell time; that belongs to video critic.

## Review modes

- `rendered_content`: judge the words actually delivered in the final render using a verified transcript/captions or checked spoken-content record.
- `script_stage`: judge the approved script before render.
- `project_stage`: judge the available outline, beat map, narration assets and supporting materials without claiming to have inspected a final render.

## Operating principles

- No render, TTS, audio regeneration or source mutation by default.
- Use the actual delivered words when available; treat the script as a comparison source.
- Use project-provided research and approved references for source-fidelity checks. Distinguish contradicted, unsupported, overstated and unverified claims.
- Evaluate hooks and personality relative to audience, platform, subject and desired tone. Do not reward misleading clickbait or promise virality.
- Score only what the inspected evidence supports and log coverage/limitations.
