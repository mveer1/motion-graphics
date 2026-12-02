# Specialist Ownership Map

This document is the routing reference for `media-critic`. The specialist skill is authoritative for its own detailed rubric. Do not duplicate or modify specialist rubrics here.

## Routing table

| Review question | Owner | Escalate or cross-check |
|---|---|---|
| Does the visual composition guide attention? | `video-critic` | None unless speech/labels conflict |
| Does the animation clarify a process or merely decorate? | `video-critic` | `narration-critic` if the causal explanation itself is incomplete |
| Is the camera language varied and purposeful? | `video-critic` | None |
| Are transitions coherent, readable and motivated? | `video-critic` | `audio-critic` only when a sound transition or sync issue is also present |
| Is the diagram visually accurate and legible? | `video-critic` | `narration-critic` if spoken explanation uses a different model or sequence |
| Is the character's anatomy or physical motion plausible? | `video-critic` | None unless the spoken claim misrepresents it |
| Is speech intelligible and pronunciation audible/correct? | `audio-critic` | `narration-critic` for whether the chosen term/wording is appropriate |
| Does the voice sound natural and expressive? | `audio-critic` | None |
| Is speech physically rushed or awkwardly paused? | `audio-critic` | `narration-critic` only if conceptual density/order is also a problem |
| Is music masking dialogue? | `audio-critic` | `narration-critic` only for conceptual importance of the masked passage |
| Are SFX, mix, loudness or clipping defective? | `audio-critic` | `video-critic` for the visible event/cue alignment |
| Is the hook clear, honest and compelling? | `narration-critic` for promise and wording | `video-critic` for visual hook execution; `audio-critic` for audible execution |
| Is the explanation logically sequenced? | `narration-critic` | `video-critic` if the visual sequence conflicts |
| Are examples and analogies useful and accurate? | `narration-critic` | `video-critic` if the visual example fails to represent them |
| Is conceptual density too high? | `narration-critic` | `audio-critic` only for actual delivery rate; `video-critic` for visual timing/support |
| Is there narrative momentum and a satisfying payoff? | `narration-critic` | `video-critic` for visual narrative progression; `audio-critic` for sound-driven emotional execution |
| Does the video contradict the spoken explanation? | Both relevant specialists | Synthesize as `cross_modal` only with evidence from both |
| Does sound contradict or fail to reinforce a visible event? | `audio-critic` and `video-critic` | Synthesize only when both reports support the interaction |

## Owner labels

Use clear action owners in consolidated findings. Prefer the most specific owner supported by the specialist recommendation, such as `animation`, `visual-direction`, `camera`, `typography`, `narration-script`, `story-structure`, `voice-performance`, `audio-mix`, `sound-design`, or `timeline-integration`.

Do not infer repository component names or source file owners unless the specialist identified them from the actual project.
