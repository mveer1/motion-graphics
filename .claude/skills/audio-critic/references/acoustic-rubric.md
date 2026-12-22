# Audio Critic — Acoustic Evaluation Rubric

Score each dimension from 1 to 5 using the common anchors:

- **1 — Broken:** unusable or seriously defective; the dimension fails its core purpose.
- **2 — Weak:** recurring audible or measurable problems materially reduce quality.
- **3 — Competent:** functional and acceptable, but uneven, generic or under-polished.
- **4 — Strong:** deliberate, intelligible and well-controlled, with limited weaknesses.
- **5 — Exceptional:** unusually clear, expressive and polished; supported by multiple concrete examples.

A 5 requires positive evidence, not merely absence of obvious defects. Use N/A only when the element is genuinely absent or irrelevant. Use `not_assessed` when evidence or listening capability is insufficient; do not disguise missing evidence as N/A.

## Weighted dimensions

| ID | Dimension | Weight |
|---|---|---:|
| A1 | Speech intelligibility and articulation | 14 |
| A2 | Pronunciation execution and terminology clarity | 10 |
| A3 | Voice naturalness, consistency and artifact control | 10 |
| A4 | Vocal expression, prosody and emphasis | 10 |
| A5 | Spoken delivery timing and pause execution | 8 |
| A6 | Recording, encoding and source quality | 10 |
| A7 | Music suitability and emotional fit | 7 |
| A8 | Music balance, ducking and continuity | 9 |
| A9 | SFX quality, placement and restraint | 9 |
| A10 | Overall mix, dynamics, loudness and headroom | 8 |
| A11 | Audio continuity and audio-visual synchronization | 5 |
| | **Total** | **100** |

Weighted points = `weight × score / 5`.

Audio score /100 = `100 × sum(weight × score / 5) / sum(applicable weights)`.

Audio score /10 = audio score /100 ÷ 10. Round only for display. If a dimension is genuinely N/A, remove its weight from the denominator and explain why. If a dimension was not assessed because listening/tools were unavailable, mark it `not_assessed`; do not calculate a misleading complete score. A partial score may be shown only with an explicit applicable-weight denominator and a `partial` review status.

## A1 — Speech intelligibility and articulation (14)

Can the listener reliably understand the words in the final mix?

Inspect:
- consonant clarity and syllable separation;
- swallowed, slurred or clipped words;
- intelligibility during dense or fast passages;
- intelligibility under music/SFX;
- vocal level consistency across scenes;
- excessive breath noise, mouth clicks or harsh sibilance when they interfere with understanding.

Penalize:
- masked speech;
- clipped beginnings/endings of words;
- muffled, distant or distorted voice;
- repeated articulation problems;
- inconsistent level that forces the listener to adjust volume.

Do not score whether the sentence itself is understandable as an idea; that belongs to `narration-critic`.

## A2 — Pronunciation execution and terminology clarity (10)

Are names, technical terms, acronyms, numbers and specialist vocabulary spoken clearly and consistently?

Inspect against a trusted reference such as the narration source, approved pronunciation glossary or project research. Check:
- phoneme execution;
- stress placement;
- acronym and abbreviation reading;
- consistency when a term recurs;
- number/unit pronunciation;
- phonetic respellings or voice-director annotations when present.

Do not guess the correct pronunciation of an unfamiliar name. State the reference used and uncertainty. If the source spelling itself looks wrong or ambiguous, hand it to `narration-critic` rather than silently correcting it.

## A3 — Voice naturalness, consistency and artifact control (10)

Does the voice sound clean and coherent across the whole film?

Inspect:
- robotic or synthetic artifacts;
- unnatural phoneme joins;
- pitch/timbre jumps between clips;
- inconsistent loudness or room tone;
- clipped breaths, clicks, crackle or digital glitches;
- abrupt edits between per-scene voice clips;
- unnatural pauses caused by clip assembly.

Synthetic narration is not automatically a defect. Judge the audible result against the intended brand, audience and style.

## A4 — Vocal expression, prosody and emphasis (10)

Does the voice deliver the words with suitable expression?

Inspect:
- stress on important words;
- meaningful intonation and sentence endings;
- vocal energy appropriate to subject and moment;
- variation in pitch and emphasis;
- conversational versus monotonous delivery;
- credible emotional restraint for serious material;
- consistency of narrator identity.

Penalize monotony, exaggerated artificial enthusiasm, random emphasis, sing-song delivery and emotional mismatch. Do not penalize a deliberately calm documentary voice merely because it is not energetic.

## A5 — Spoken delivery timing and pause execution (8)

This dimension measures the acoustic timing of speech, not the conceptual complexity of the script.

Inspect:
- actual words-per-minute over defined speech intervals when transcript/timing supports it;
- articulation at the measured rate;
- pause lengths between clauses and sections;
- clipped starts/ends;
- breaths and silence that sound natural;
- whether the voice rushes through numbers, names or lists;
- whether timing creates awkward gaps or collisions.

Report the measured interval and method. Do not apply one universal WPM target to all voices or subjects. A calm documentary, energetic short and technical tutorial may require different delivery. If the problem is too many ideas per minute, hand it to `narration-critic` as cognitive pacing rather than scoring it here.

## A6 — Recording, encoding and source quality (10)

Is the underlying audio technically clean?

Inspect:
- clipping and distortion;
- hiss, hum, clicks, crackle or background noise;
- codec artifacts, warbling or metallic tones;
- channel anomalies or unexpected stereo collapse;
- sample-rate/channel metadata mismatches;
- dropouts, damaged segments and discontinuities.

Use FFprobe/FFmpeg/Earshot measurements where available. A compressed final AAC stream is not automatically bad; judge the delivered format and actual audible impact. Distinguish source defects from final-encode defects where stems are available.

## A7 — Music suitability and emotional fit (7)

Does the music support the subject, tone and structure?

Inspect:
- genre, instrumentation and mood suitability;
- whether the music distracts from or contradicts the content;
- whether changes/sections support narrative progression;
- repetition, fatigue and loop seams;
- whether silence is more effective in specific moments.

Do not assume every scene needs music. Motion Lab often uses a dim themed music bed, but project settings and creative intent take precedence.

## A8 — Music balance, ducking and continuity (9)

Does the music coexist with speech without masking it?

Inspect:
- relative level under speech and pauses;
- masking in the midrange or during emphasized dialogue;
- appropriate ducking and recovery;
- sudden level changes;
- loops, edits and fade boundaries;
- whether music starts/ends cleanly;
- whether the bed competes with important SFX.

Motion Lab guidance (`MGL-011`) places the themed bed `24–28 LU` below speech in the final mix (about `-40` to `-44 LUFS` in a `-16 LUFS` master) as the house target, not a universal pass/fail threshold. Use project settings and listening. Do not treat this value as a substitute for measured final mix loudness or perceived balance.

## A9 — SFX quality, placement and restraint (9)

Do sound effects add purposeful emphasis, texture or physicality?

Inspect:
- whether the effect matches the visible action or information event;
- timing and duration;
- level relative to voice and music;
- timbral quality and consistency;
- repetition and overuse;
- abrupt tails or unnatural cutoffs;
- unnecessary whooshes, clicks, impacts or risers.

Motion Lab guidance suggests tactile micro-SFX roughly 12–18 dB below voice as a starting convention. Do not treat it as a universal target. Educational cross-dissolves should not receive generic whoosh sounds. A quiet or absent SFX track can score highly if sound is not needed.

## A10 — Overall mix, dynamics, loudness and headroom (8)

Does the final mix feel balanced and controlled from beginning to end?

Inspect:
- integrated loudness and loudness range when measurable;
- true peak and available headroom;
- clipping or limiter pumping;
- dialogue/music/SFX relationships;
- abrupt changes in perceived loudness;
- over-compression or excessive dynamic swings;
- channel balance and mono compatibility when relevant;
- consistency across sections and export versions.

Use project/platform delivery targets when explicitly defined. If no target exists, report measurements without pretending there is one universal LUFS or true-peak requirement. A good peak reading does not prove a good mix.

## A11 — Audio continuity and audio-visual synchronization (5)

Is sound continuous and aligned with the visual events it is intended to accompany?

Inspect:
- audible event placement relative to cuts/actions/reveals;
- narration timing versus scene changes where timing is prescribed;
- SFX synchronization to visible movement;
- music transition placement;
- missing, duplicated or truncated audio;
- accidental silence, clicks or discontinuities at edit boundaries;
- obvious audio lead/lag or drift.

Do not demand frame-level sync for every narration phrase. Evaluate the intended relationship. Distinguish a sound that is early/late from a visual that is poorly timed; hand visual-timing issues to `video-critic`.

## Critical failure overrides

A weighted average must not hide a release-blocking audio defect. Flag a critical failure when evidence shows:
- speech in a key section is materially unintelligible;
- a key name, number, unit or technical term is spoken so incorrectly that it changes the intended meaning;
- severe clipping, distortion, corruption, dropouts or missing audio affect important content;
- music/SFX consistently mask narration;
- a major segment has unintended silence or missing narration;
- synchronization failure makes essential spoken content or sound events materially confusing;
- the delivered audio stream is absent, broken or unusable.

A critical failure sets overall status to `fail_critical_issue` regardless of numeric average. State exact evidence and affected intervals. Do not trigger a critical failure for subjective preference alone.

## Evidence discipline

Every scored dimension should have evidence. Evidence may be:
- `listening`: directly heard in an identified interval;
- `measurement`: FFprobe, FFmpeg, Earshot or other tool output;
- `source_file`: narration text, timeline or stem used to diagnose a point;
- `metadata`: stream/codec properties.

A metric is not evidence for a perceptual claim. A transcript is not evidence that pronunciation sounds natural. If a model cannot listen, it cannot score listening-dependent dimensions confidently.
