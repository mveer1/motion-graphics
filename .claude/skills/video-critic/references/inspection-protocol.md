# Video Critic — Inspection Protocol and Tool Playbook

This document is an execution recipe for a smaller multimodal model. Prefer a few verified, high-value tool calls over speculative tool use.

## 1. Tool discovery

First inspect the repository/project instructions. Then check which tools are available:

```bash
command -v ffprobe
command -v ffmpeg
command -v hyperframes
command -v python
command -v python3.12
```

Check command help before using uncertain flags:

```bash
python scripts/frame-review.py --help
python scripts/motion-qa.py --help
python scripts/studio.py --help
hyperframes snapshot --help
```

A missing tool is a limitation, not a reason to invent output. Keep going with the tools that exist.

## 2. Evidence priority

Use evidence in this order:

1. Actual exported video and its extracted frames/sequences.
2. Existing frame-review contact sheets/reports generated from the relevant composition.
3. Fresh HyperFrames snapshots from the exact current composition.
4. Browser/Playwright preview of the current composition.
5. Storyboard, visual plan, composition source and asset metadata to explain intent.
6. Source code inspection alone (intent/diagnostic evidence only, never proof of rendered appearance).

Do not treat snapshots from a stale project source as current render evidence. Do not assume the current render matches the working tree.

## 3. Project file discovery

For studio projects, determine the exact slug and inspect only relevant files:

```text
projects/<slug>/
  project.json
  brief.json
  storyboard.json
  beatmap.json
  visual-plan.json
  src/
  qa/frame-review/
  qa/motion/
  qa/creative-review.json
  renders/
  out/ or delivery metadata
```

For legacy projects, inspect the actual directory and follow `AGENTS.md`/`ARCHITECTURE.md`. Do not force a `project.json` workflow onto legacy folders.

Useful checks:

```bash
python scripts/studio.py validate <slug>
python scripts/studio.py script <slug>
python scripts/motion-qa.py project <slug> --expect-audio
```

Read current CLI help if this command shape differs in the checkout. Avoid `--probe` or fresh browser work until existing cached results prove insufficient.

## 4. Metadata probe for a rendered file

```bash
ffprobe -v error \
  -show_entries format=filename,duration,size:stream=index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,pix_fmt,duration \
  -of json <video-file>
```

Record exact duration, dimensions and frame rate. Note missing metadata. Do not assume nominal dimensions from the filename.

## 5. Sampling strategy

Build a timestamp list before extracting frames.

### Short (up to 60 seconds)
- Inspect opening 0–5 seconds densely.
- Sample all distinct scenes and scene boundaries.
- Inspect ending and payoff.
- Usually 15–35 frames/representative views is enough for first pass, depending on scene density.

### Mid (60–180 seconds)
- Initial scan about every 5–8 seconds, plus boundaries.
- Inspect all distinct composition types at least once.
- Add 3–6 frame sequences around representative animation/transition events.

### Long (over 180 seconds)
- Initial scan about every 10–20 seconds plus chapter/scene boundaries.
- Scan the full contact sheet before judging variety or repetition.
- Select targeted sequences around defects and representative scenes.
- Do not inspect hundreds of redundant frames unless there is a specific reason.

These are starting points, not quotas. Increase sampling when the content changes rapidly or the first pass reveals uncertainty.

### Scene boundary inspection
For each important boundary, inspect:
- last frame(s) of outgoing scene;
- first frame(s) of incoming scene;
- the transition midpoint or action overlap.

### Motion inspection
For a motion quality claim, inspect a contiguous sequence (for example, 6–12 frames spread over the action) rather than widely spaced stills. For fast motion, sample closer together. A single still proves only appearance at that instant.

## 6. Extract frames with FFmpeg

Single frame:

```bash
ffmpeg -ss 12.5 -i <video-file> -frames:v 1 -q:v 2 /tmp/video-frame-12_5.jpg
```

Short sequence around a moment:

```bash
ffmpeg -ss 12.0 -i <video-file> -t 1.5 -vf "fps=6" -q:v 2 /tmp/video-sequence-%03d.jpg
```

If extracting multiple timestamps, use a temporary directory and a deterministic naming convention that includes timestamp. Verify all files were written. Do not overwrite project assets or tracked outputs.

## 7. Contact sheets and snapshots

Use existing `qa/frame-review/` artifacts first. If they are missing and fresh preview inspection is needed, consider:

```bash
python scripts/frame-review.py <slug> --fonts google
```

Check the repository lock policy before launching browser/Playwright work. `frame-review.py` may take a host/browser lock; do not run it concurrently with render, TTS or other headless Chrome work. Google-font stand-ins may differ from render-host bundled fonts.

For a current HyperFrames composition, check:

```bash
hyperframes snapshot --help
```

Then run only from the correct project composition directory, for example:

```bash
hyperframes snapshot . --at 0,2,5,12
```

The exact timestamp syntax may vary by installed HyperFrames version; follow `--help`. Record the actual output paths and inspect the images. A snapshot of a live composition is not a substitute for reviewing the final MP4 when the exported file exists.

For Playwright, prefer the repository's `frame-review.py` harness over writing a new browser script. Use a separate ad hoc Playwright session only when a specific interactive or viewport-dependent question cannot be answered by the existing harness, and obey the host lock.

## 8. Coverage log

Maintain a compact internal table:

| Time | Scene/purpose | Visual subject | Composition/framing | Main motion | Boundary/transition | Issue |
|---|---|---|---|---|---|---|

At minimum, the evidence set should cover:
- opening hook;
- each materially different scene archetype;
- each chapter or major section;
- at least one example of each repeated character/diagram pattern;
- representative transitions;
- important demonstrations;
- conclusion/end card.

When a criterion is not inspected, do not score it as if inspected.

## 9. Tool limitations and confidence

Confidence labels:
- **High:** directly inspected rendered frames/sequences across the relevant interval and corroborated by metadata/QA where useful.
- **Medium:** representative sample and relevant source/QA evidence, but incomplete temporal coverage.
- **Low:** source-only, sparse frames, uncertain timestamps or limited tool access.

Examples:
- Source-only composition review: cannot confirm actual easing, clipping after render or export quality.
- Contact sheet only: can assess visual variety and broad composition, but not smoothness or exact timing.
- Single frame only: cannot assess camera movement, transitions, motion continuity or animation quality.
- Video without narration text: can judge image craft but not whether visuals match each spoken idea.
- No Playwright: does not prevent reviewing an exported video if the actual MP4 and frame extraction are available.

## 10. Stop conditions

Do not keep collecting evidence once:
- every materially different scene type has been sampled;
- the opening, middle, ending and key transitions have coverage;
- important claims have enough evidence to support or reject them;
- further sampling is unlikely to change the score or recommendations.

If a potential critical issue requires more evidence, collect only the specific additional frames/sequence needed.
