# Audio Critic — Inspection Protocol and Tool Playbook

This is an execution guide for smaller multimodal models. Prefer a few reliable tool calls and targeted listening over repeated full-file processing.

## 1. Tool discovery

Inspect repository instructions first. Check the environment:

```bash
command -v ffprobe
command -v ffmpeg
command -v python3.12
command -v sox
command -v whisper
```

Check project command help before using uncertain options:

```bash
python scripts/studio.py --help
python scripts/studio.py captions --help
.venv/bin/earshot --help
.venv/bin/earshot measure --help
```

Do not install packages or assume a command exists. Do not use a CLI command whose syntax has not been verified in the current environment.

## 2. Evidence hierarchy

1. Actual final exported audio/video mix, listened to directly.
2. Isolated project stems listened to in context to diagnose causes.
3. Reliable measurements on the final mix and relevant stems.
4. Word-aligned transcript/timing, narration text and project audio configuration.
5. Existing QA reports and build metadata.
6. Source scripts or mixing code (intent/diagnostic evidence only, not proof of delivered sound).

The final mix is the deliverable. Stems are diagnostic evidence.

## 3. Resolve the project and audio files

Find the exact target. For a studio project, likely context includes:

```text
projects/<slug>/
  project.json
  brief.json
  src/narration.json
  audio/
    timeline.json
    words.json
    narration-full.wav (or another actual file name)
    sfx-track.wav (optional)
    bgm.wav (optional)
  renders/<format>/final.mp4
  qa/
```

This is an illustrative layout, not a promise that every file exists. Search the actual project directory and follow the project's mix configuration. For legacy projects, use their real directory structure and the workflow in `AGENTS.md`.

Record:
- final deliverable path;
- actual audio stream index/indices;
- expected voice/music/SFX assets;
- stems found and missing;
- render freshness or uncertainty.

## 4. Probe stream metadata

Rendered video:

```bash
ffprobe -v error \
  -show_entries format=filename,duration,size:stream=index,codec_type,codec_name,sample_rate,channels,channel_layout,bit_rate,duration \
  -of json <video-file>
```

Standalone audio:

```bash
ffprobe -v error \
  -show_entries format=filename,duration,size:stream=index,codec_name,sample_rate,channels,channel_layout,bit_rate,duration \
  -of json <audio-file>
```

Check multiple audio streams, missing/short streams, channel layout, sample rate, duration and codec. Metadata is not a subjective sound-quality score.

## 5. Listen systematically

If the model/agent can hear audio, listen to the actual final mix.

Minimum coverage:
- opening: first seconds, pre-roll, first spoken word and first music/SFX entrance;
- middle: every distinct section/chapter and at least one dense passage;
- ending: final sentence, tail, fade and any end card/music continuation;
- transitions: representative scene boundaries and music/SFX changes;
- special content: names, acronyms, numbers, units and repeated technical terms;
- suspected issues: replay exact intervals to confirm.

For a short piece, listen to the entire mix. For a longer piece, sample the full timeline systematically and inspect targeted 10–30 second segments; increase coverage when the first pass finds variability or suspected defects. Do not claim full listening if only samples were heard.

Use headphones or a reliable playback path when available. If only laptop speakers are available, say that low-frequency and stereo judgements are limited.

## 6. Extract a diagnostic copy

Inspect stream indices first. Extract the correct stream into a temporary location, preserving channels and sample rate where possible:

```bash
mkdir -p /tmp/audio-critic
ffmpeg -y -i <video-file> -map 0:a:0 -vn -c:a pcm_s24le /tmp/audio-critic/final-mix.wav
```

Use the actual audio stream selector if it is not `0:a:0`. Do not force mono or downsample the only diagnostic copy. Preserve the original and operate on the temporary copy.

Create a targeted listening clip:

```bash
ffmpeg -y -ss <start-seconds> -i /tmp/audio-critic/final-mix.wav \
  -t <duration-seconds> -c:a pcm_s24le /tmp/audio-critic/segment.wav
```

Never write temporary files into tracked assets or overwrite source stems.

## 7. Objective audio analysis

Use only measurements that answer an actual question.

### Loudness and true peak

```bash
ffmpeg -hide_banner -i <audio-file> -af ebur128=peak=true -f null -
```

Record integrated loudness, loudness range and true peak if reported. Compare against configured delivery requirements when present. If none exist, report the measurement without inventing a universal target.

### Sample peak / RMS / statistics

```bash
ffmpeg -hide_banner -i <audio-file> -af astats=metadata=1:reset=0 -f null -
```

### Potential silence or dropouts

```bash
ffmpeg -hide_banner -i <audio-file> -af silencedetect=noise=-45dB:d=0.25 -f null -
```

Silence detection is a locator only. A pause may be deliberate; noise thresholds depend on the recording and mix.

### Earshot

If the repository's Earshot environment is installed, inspect `measure --help` and use the supported measurement command. Save exact output or record the reported metrics. Earshot is a diagnostic aid, not a creative reviewer.

### Speech rate

Use a trusted transcript and word times if available. Calculate WPM only over explicit speech intervals. State whether pauses are included, and distinguish local speaking rate from average film-wide rate. A universal WPM pass/fail threshold does not exist.

## 8. Stem analysis

When stems exist, compare them with the final mix:

| Stem | Diagnostic questions |
|---|---|
| Voice/narration | Is the defect in the source voice or introduced by mixing? Are edits, joins, pronunciation and levels clean? |
| Music | Is its character appropriate? Are loop seams and fades audible? Does it conflict with speech? |
| SFX | Are cues appropriate, synchronized, consistent and restrained? |
| Final mix | Does the combined result preserve speech clarity, dynamics and continuity? |

Do not assess music balance using the music stem alone. Listen to voice + music together. Do not assume a separate stem is what viewers hear.

## 9. Synchronization review

When the video/timeline is available, check:
- SFX onset versus the action/reveal it represents;
- voice clip boundaries versus narration cue timing;
- music edits versus section changes;
- audio drift or obvious offsets;
- clipped syllables at scene boundaries;
- accidental gaps, duplicated speech or truncated tails.

Not every narrated word must be synced to an object movement. Evaluate the intended cue and the actual audible result.

If the audio event is correctly timed but the visual event is late/early, hand the visual timing defect to `video-critic`.

## 10. Coverage log

Keep a compact record:

| Start–end | Section/event | What was listened to | Tool/metric | Observation | Confidence |
|---|---|---|---|---|---|

Record the exact sample intervals. Include the opening, representative middle sections, ending, major transitions and any specific issue under investigation.

## 11. Confidence and limitations

- **High:** direct listening across the relevant intervals plus appropriate measurements or source corroboration.
- **Medium:** direct listening to representative samples and some objective evidence, but incomplete temporal coverage.
- **Low:** limited listening, incomplete stream access, source-only evidence or unclear timing.

If the agent cannot perceive audio:
- perform metadata and signal measurements only;
- mark voice naturalness, pronunciation quality, emotional delivery, music taste, SFX taste and perceived balance as `not_assessed` where listening is essential;
- do not score those dimensions based on transcript or waveform alone;
- return `partial` status and explicitly request a reviewer with audio-perception capability for the remaining criteria.

## 12. Stop conditions

Stop collecting evidence when:
- all expected audio streams are identified;
- the opening, representative middle sections and ending have been covered;
- each distinct voice/music/SFX arrangement has a representative sample;
- potential critical defects have been replayed and confirmed or rejected;
- further sampling is unlikely to change the score or recommendations.

Do not repeatedly process the same audio or generate unnecessary transcripts.
