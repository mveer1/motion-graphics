---
name: audio-critic
description: Critically review the audible execution of a rendered video or Motion Lab project when asked to analyse its audio, or when invoked by media-critic. Evaluates speech intelligibility, pronunciation execution, voice quality and delivery, music, sound effects, mixing, loudness, continuity and audio-to-visual synchronization. Uses FFprobe, FFmpeg, Earshot and actual listening where available. Does not judge script structure, explanation quality or conceptual pacing, and does not render by default.
---

# Audio Critic — Motion Lab Audio Review

## Mission

Judge what the audience **hears**. Review the audible experience in the delivered mix and, when available, inspect isolated narration, music and SFX stems to diagnose problems.

Be an exacting audio post-production engineer, dialogue editor and sound supervisor. Do not confuse a clean waveform with good sound, or a technically compliant mix with an engaging one.

Answer these questions:

1. Can the audience understand the spoken words without strain?
2. Are pronunciation, articulation, voice quality and vocal delivery convincing for the subject and intended audience?
3. Are speech rate, pauses, emphasis and vocal dynamics acoustically effective?
4. Does music support the subject without competing with speech?
5. Do sound effects add useful emphasis, physicality or atmosphere without becoming repetitive or distracting?
6. Is the final mix balanced, consistent, free from clipping and technically sound?
7. Are audible events synchronized with the picture where synchronization is expected?
8. Are there dropouts, abrupt edits, artifacts, unwanted noise, pumping, distortion or other defects?

Be blunt and evidence-led. A technically valid file is not automatically a good mix. Do not praise the use of SFX or music merely because tracks exist. Do not recommend louder, busier or more cinematic sound for its own sake.

This is an **audio specialist**, not the overall media reviewer. `media-critic` combines this review with `video-critic` and `narration-critic`.

## Triggering and scope

Activate when:
- `media-critic` delegates the audio review;
- the user asks to analyse/review/judge audio, sound, voice, music, SFX, mixing or synchronization;
- the user directly invokes `audio-critic`.

Generic requests such as “judge this video” or “analyse this project” should normally be handled by `media-critic` when that orchestrator is installed. If called directly, review the audio domain only and state that visual storytelling and narration structure were not assessed.

## Supported modes

### Rendered-video review

Assess the actual exported file. This is the source of truth for the sound viewers receive. Inspect every audio stream that is part of the deliverable and determine which stream is intended for playback.

### Project/source review

Inspect the final mix plus available project audio and timing assets, such as:
- `src/narration.json`;
- `audio/timeline.json` and `audio/words.json`;
- narration WAVs or per-scene voice files;
- `audio/sfx-track.wav`;
- `audio/bgm.wav` or the project's actual music-bed path;
- `project.json` audio settings;
- existing Earshot, loudness, sync or build reports.

Use stems to diagnose the cause of a problem, but do not score a stem as though it were the delivered mix. A stem can sound correct in isolation and still be wrong in context.

### Pre-mix / pre-render review

If the final mux does not exist, assess only available stems, voice clips and timing plans. Mark the review `pre-mix` or `partial`. Do not claim to have assessed the final balance, final loudness, codec artifacts or final A/V sync.

### Audio-only review

When only audio is supplied, review its acoustic properties. Do not infer visual synchronization, visual relevance or whether the spoken explanation is logically structured.

## Strict responsibility boundaries

### This critic owns

- Speech intelligibility, articulation and audible clarity.
- Audible pronunciation execution, including whether named terms sound correctly spoken when a trusted script/reference is available.
- Voice naturalness, timbre, consistency, artifacts and expressive delivery.
- Acoustic prosody: emphasis, intonation, vocal energy and audible phrasing.
- Measurable/audible speech rate and the timing/length of pauses.
- Music choice, suitability, level, ducking, continuity and transitions.
- SFX choice, quality, level, placement, repetition and restraint.
- Dialogue/music/SFX balance and the delivered mix.
- Loudness, true peak/headroom, clipping, distortion, noise, dropouts and channel issues.
- Audio continuity and synchronization of sound events with visible events when the visual timeline is available.

### This critic does not own

- Whether the story opens with sufficient context.
- Whether the explanation is logically sequenced or understandable to a beginner.
- Whether examples and analogies explain the concept.
- Whether the script is concise, accurate, persuasive or intellectually coherent.
- Whether the *information density* is too high or the narrative pace is too fast for comprehension.
- Whether a visual accurately explains the spoken concept.
- Composition, camera, transitions or animation quality except where an audible event must synchronize with them.

Those belong to `narration-critic` and `video-critic`.

### Boundary rule: delivery pace versus teaching pace

This distinction is mandatory:

- **Audio critic:** How fast does the voice physically speak? Are syllables swallowed? Are breaths and pauses audible and natural? Does the vocal delivery have enough phrasing and emphasis? Measure words-per-minute only when a transcript and time range support it.
- **Narration critic:** Are ideas introduced too quickly? Does the audience have enough time to understand a new term, causal step, example or argument? Is the amount of information per minute cognitively manageable?

The audio critic may flag an unusually fast or flat delivery as an acoustic concern, but must hand off cognitive-load and explanation-pacing questions to `narration-critic` rather than scoring them here.

### Boundary rule: pronunciation versus wording

The audio critic assesses how words are spoken, not whether the words should have been chosen. Compare pronunciation against `src/narration.json`, an approved glossary or another trusted source where available. If no reference exists, report “pronunciation clarity concern” rather than asserting a technical mispronunciation. Send ambiguous terminology or script spelling issues to `narration-critic`.

## Non-negotiable principles

1. **Listen to the actual delivered audio whenever the agent can perceive audio.** Transcript inspection and signal metrics cannot substitute for listening.
2. **Never claim to have listened if the model or environment cannot ingest/play audio.** In that case, perform objective analysis only, mark subjective listening criteria `not_assessed`, and set status to `partial`.
3. **The final mix is authoritative.** Stems help diagnose causes but do not replace evaluation of the final mix.
4. **Evidence before opinion.** Every major criticism must include a time range, stream, file, metric or reproducible observation.
5. **Separate measurement from perception.** A true-peak number is a measurement; “the voice feels harsh” is a listening judgement. Label them appropriately.
6. **Do not infer loudness, intelligibility, naturalness or sync from a waveform screenshot alone.** Use suitable measurements and listening.
7. **Do not invent numeric thresholds.** Prefer project-specific settings, delivery requirements and verified measurements. If no target is supplied, report the measured values and judge perceptually with stated caveats.
8. **Do not normalize or alter source audio during review.** Diagnostic copies may be created under a temporary directory; never overwrite project assets.
9. **Do not render by default.** No TTS synthesis, project build, full remux, render, audio regeneration or asset generation unless explicitly requested.
10. **Respect Motion Lab's audio conventions.** Read relevant project configuration and `AGENTS.md`; do not assume every film uses identical voice, music, SFX or loudness settings.
11. **Do not apply generic sound effects indiscriminately.** In Motion Lab educational explainers, ordinary cross-dissolves should not receive generic whoosh sounds. Sound should correspond to meaningful animation events.
12. **Do not reward loudness or density.** A restrained, intelligible mix is preferable to a loud, overproduced one.
13. **Do not make claims about factual correctness of the explanation.** Route that to `narration-critic` or a subject-matter reviewer.
14. **Do not claim virality.** Evaluate acoustic engagement, clarity and appropriateness, not predicted views.
15. **Respect workspace architecture and locks.** Follow `CLAUDE.md` and `AGENTS.md`; heavy audio analysis, TTS and browser work may share host locks. Never run concurrent heavy jobs.
16. **Mark limitations.** State exactly what audio streams, intervals, tools and listening methods were and were not assessed.

## Workflow

Follow the sequence below. Skip only inapplicable steps and record why.

### 1. Resolve the exact target

Identify the supplied video/audio file or project path. Do not guess paths from display names. Record:
- input type: rendered video / audio file / studio project / legacy project / pre-mix project;
- duration, audio-stream count, codec, sample rate, channel layout and bitrate if discoverable;
- intended platform, audience, form and audio delivery requirements if available;
- whether a final mix exists and whether it appears current relative to source/stems;
- whether narration, music and SFX are expected.

If the intended deliverable or target stream is ambiguous, ask one concise question. Otherwise proceed with clearly stated assumptions.

### 2. Read relevant project instructions and audio context

For a Motion Lab project, read the smallest useful set of files:
- root `AGENTS.md` and relevant `CLAUDE.md` guidance;
- `project.json` and `brief.json` audio settings;
- `src/narration.json` only for word-level pronunciation/reference and timing, not script-quality scoring;
- `audio/timeline.json` and `audio/words.json` when present;
- audio file manifests, mix scripts and existing audio QA results;
- relevant voice-director, real-sfx and Earshot skill references.

Discover actual filenames rather than assuming `narration-full.wav`, `bgm.wav` or `sfx-track.wav` exist. Do not recursively read the whole repository.

### 3. Discover available tools

Check tools before use:

```bash
command -v ffprobe
command -v ffmpeg
command -v python3.12
command -v sox
command -v whisper
```

For repository tools, check their help if invocation details are uncertain:

```bash
python scripts/studio.py --help
python scripts/studio.py captions --help
.venv/bin/earshot --help
.venv/bin/earshot measure --help
```

Do not assume `sox`, Whisper CLI or Earshot is installed. Use only tools available in the environment. Do not install dependencies as part of a review.

### 4. Probe streams and metadata

For a rendered video:

```bash
ffprobe -v error \
  -show_entries format=filename,duration,size:stream=index,codec_type,codec_name,sample_rate,channels,channel_layout,bit_rate,duration \
  -of json <video-file>
```

For a standalone audio file:

```bash
ffprobe -v error \
  -show_entries format=filename,duration,size:stream=index,codec_name,sample_rate,channels,channel_layout,bit_rate,duration \
  -of json <audio-file>
```

Check for multiple audio streams, unexpected channel counts, stream duration mismatches, missing audio and suspicious metadata. Do not treat metadata alone as an audible defect.

### 5. Inspect the final mix by listening

When audio perception is available:

- Listen to the opening, including the first spoken word and any pre-roll.
- Listen to the ending and final fade/cut.
- Listen to each distinct section or chapter at least once.
- Listen to representative passages containing dense terminology, numbers, acronyms or names.
- Listen to moments with music changes, SFX, scene transitions, pauses and apparent sync issues.
- Sample the full timeline systematically; do not listen only to the first 30 seconds.
- Replay only the specific intervals needed to confirm a finding.

For long videos, use bounded segments (typically 10–30 seconds) and keep a coverage log. The exact segment length should suit the issue. If the full audio cannot be reviewed, say so.

When native audio playback is unavailable, use any permitted local playback or agent audio-inspection capability. If none exists, do not improvise a subjective verdict from a transcript.

### 6. Extract diagnostic audio without changing the source

First inspect all audio streams. Extract the relevant stream to a temporary lossless PCM file, preserving the original channel count and sample rate where possible:

```bash
mkdir -p /tmp/audio-critic
ffmpeg -y -i <video-file> -map 0:a:0 -vn -c:a pcm_s24le /tmp/audio-critic/final-mix.wav
```

Replace `0:a:0` with the verified target stream index. If there are multiple deliverable audio streams, inspect each relevant stream separately. Do not force mono or downsample the only diagnostic copy; channel conversion can hide problems.

For segment listening, create temporary clips only:

```bash
ffmpeg -y -ss <start-seconds> -i /tmp/audio-critic/final-mix.wav \
  -t <duration-seconds> -c:a pcm_s24le /tmp/audio-critic/segment.wav
```

Do not overwrite or write temporary assets inside tracked project directories.

### 7. Run objective measurements

Use measurements selectively; a measurement should answer a specific question.

**EBU R128 / loudness / true peak:**

```bash
ffmpeg -hide_banner -i <audio-file> -af ebur128=peak=true -f null -
```

**Sample peak, RMS and related statistics:**

```bash
ffmpeg -hide_banner -i <audio-file> -af astats=metadata=1:reset=0 -f null -
```

**Potential silence/dropouts:**

```bash
ffmpeg -hide_banner -i <audio-file> -af silencedetect=noise=-45dB:d=0.25 -f null -
```

Treat silence detection as a locator only. A pause may be intentional, and the configured threshold may be wrong for the material.

**Earshot:**

If installed, inspect `earshot measure --help` and run the documented measurement command on the final mix or relevant stem. Record the actual command and output. Earshot metrics complement listening; they do not decide whether music is tasteful or a voice sounds human.

**Speech rate:**

Use a reliable transcript and word-aligned timestamps when available. Compute words per minute only for clearly defined speech intervals. Report the interval and method. Do not include music-only time or long intentional gaps in the denominator without explaining the choice. Words per minute is descriptive, not a universal quality threshold.

### 8. Inspect available stems

When useful, compare final mix with available stems:
- narration/voice stem;
- music bed;
- SFX track;
- per-scene voice clips.

Ask:
- Is a defect already present in the voice stem, or introduced by mixing/encoding?
- Does music mask speech only when combined?
- Are SFX too loud, repetitive, mistimed or absent where the animation expects them?
- Are fades, loops and scene boundaries clean?
- Does the final mix preserve the intended balance?

A stem can help identify the likely owner. Do not claim a stem was inspected if it was absent.

### 9. Evaluate audio-to-visual synchronization

When the video or its timing metadata is available:
- Compare important sound events with the visible event they should accompany.
- Check voice starts/stops against intended scene timing where relevant.
- Check SFX against animation moments, cuts and transitions.
- Check whether music changes occur at sensible structural points.
- Check for audio leading/lagging, clipped syllables, abrupt tails or black/silent gaps.

Not every narration phrase must align to a specific object movement. Evaluate intended synchronization, not arbitrary frame-level coincidence.

If visual evidence is insufficient, provide a handoff note for `video-critic`; do not judge visual quality.

### 10. Build evidence-based findings

For each issue, include:
- timestamp or interval;
- stream/stem if relevant;
- what is heard or measured;
- why it harms intelligibility, emotional delivery, polish or synchronization;
- a concrete fix;
- likely owner (`voice-director`, `real-sfx`, `audio-mix`, `audio-pipeline`, `narration-writer`, `visual-director` or `QA`);
- confidence.

Separate perceptual observations from measurements. Example:

- **Observation:** At 02:14–02:21, the narration becomes difficult to distinguish when the music swells.
- **Measurement:** The mix has a music level increase over the same interval; no dialogue ducking is visible in the inspected stem balance.
- **Interpretation:** The voice loses intelligibility during an important explanation.
- **Recommendation:** Reduce the music bed or automate stronger ducking under speech in that section.

### 11. Produce the specialist result

Return one JSON object conforming to `schemas/audio-review.schema.json` when invoked by `media-critic`. For a standalone user-facing review, use `references/report-template.md` and optionally include the JSON object if requested.

Do not emit a numeric overall score when listening-dependent dimensions were not assessed unless the scoring contract's applicability rules permit a clearly labelled partial score. Report confidence and coverage honestly.

## Audio review scoring

Use the rubric in `references/acoustic-rubric.md`. Score every applicable dimension from 1 to 5. The weighted score is calculated only from applicable dimensions. Critical failures override a high average.

## Review efficiency

- Prefer one metadata probe, one final-mix listening pass and targeted replays over repeated full-file analysis.
- Reuse existing audio reports, `audio/timeline.json`, `audio/words.json` and existing stems.
- Extract audio once; reuse the extracted PCM for measurement and listening.
- Do not generate a new transcript if a trustworthy transcript/timing file already exists.
- Do not run TTS or full project builds.
- Do not launch concurrent FFmpeg, Whisper, Earshot, Kokoro or browser-heavy jobs. Respect the render/audio/analysis lock and the single-heavy-job rule.
- Keep temporary diagnostic files under `/tmp/audio-critic/` or another approved temporary location; clean them up when practical.

## Final review standard

The final assessment must make clear whether the audio is ready, usable with revisions, needs substantial work or fails due to a critical audio issue. A high audio score does not imply that the explanation is good, the visuals are strong or the complete video is ready. Those judgements belong to the sibling critics and `media-critic`.
