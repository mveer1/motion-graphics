# Narration Critic — Teaching & Narrative Rubric

Score each applicable dimension from 1 to 5. The dimension weights total 100. Calculate the final score using only applicable scored dimensions:

`weighted score = Σ(weight × score / 5) / Σ(applicable weights) × 100`

The score is a structured editorial judgement, not a scientific measurement or a prediction of retention, views or learning outcomes.

## Score anchors

| Score | Meaning | Interpretation |
|---|---|---|
| 5 | Excellent | Deliberate, audience-aware and unusually effective; no meaningful weakness in this dimension. |
| 4 | Strong | Works well; only localized improvements are needed. |
| 3 | Functional | Understandable and serviceable, but contains a noticeable limitation. |
| 2 | Weak | Repeated or substantial problems materially reduce comprehension or engagement. |
| 1 | Broken | Absent, incoherent, misleading or fundamentally ineffective for the stated purpose. |

Do not inflate scores because the topic is interesting or the prose sounds polished. Score the communication result.

## Dimensions

| ID | Dimension | Weight | What to judge |
|---|---|---:|---|
| N1 | Audience context & orientation | 8 | Does the piece establish who it is for, what problem/question is being addressed, and enough context/prior knowledge for the audience to follow? |
| N2 | Hook, curiosity & promise | 10 | Does the opening earn attention with a clear, relevant curiosity gap or outcome, and does the piece deliver that promise honestly? |
| N3 | Purpose & learning objective | 7 | Is there a clear reason for the piece to exist? Does each major section contribute to a useful outcome or audience question? |
| N4 | Logical structure & progression | 12 | Are concepts ordered coherently, prerequisites respected, transitions motivated, and the argument/lesson built rather than merely listed? |
| N5 | Explanation & teaching clarity | 14 | Are ideas defined, unpacked step by step, causally explained and stated precisely enough for the intended audience to understand? |
| N6 | Examples, analogies & application | 9 | Do concrete examples, comparisons, scenarios or worked applications make abstract ideas understandable without introducing misleading mappings? |
| N7 | Cognitive load & information density | 10 | Are terminology, facts, numbers and new concepts introduced at a manageable rate, grouped and reinforced where needed? |
| N8 | Storytelling & narrative momentum | 8 | Does the piece create forward movement through a question, problem, tension, consequence, discovery or transformation appropriate to the format? |
| N9 | Verbal personality & audience rapport | 6 | Is the language distinctive, human and appropriate to the topic/brand? Does humor or attitude support rather than distract from comprehension? |
| N10 | Conceptual pacing & beat rhythm | 8 | Do explanation beats have enough conceptual space? Are setup, explanation, example and reinforcement balanced? Does the piece re-orient the audience after dense sections where needed? |
| N11 | Accuracy, qualification & source fidelity | 5 | Are consequential claims internally consistent and appropriately qualified? Do they match supplied research, approved sources and glossary? Are uncertainty and limits represented honestly? |
| N12 | Synthesis, payoff & closure | 3 | Does the ending resolve the central promise, connect key points into a takeaway and stop at the right moment? |

## Dimension-specific cautions

### N1 — Audience context & orientation

Do not require a long preamble. Context can be established with one concrete scenario, a sharp contrast or a simple definition. Penalize missing prerequisites, not brevity itself.

### N2 — Hook, curiosity & promise

A hook may be a question, surprising fact, contradiction, mini-story, demonstration, practical outcome or strong framing. It need not be a loud claim. A hook that exaggerates, misleads or withholds basic context is not strong. For social-first work, inspect the first beat closely, but do not apply a fixed number of seconds to every format.

### N3 — Purpose & learning objective

A piece can be entertaining, exploratory or narrative rather than instructional. Judge clarity of purpose relative to its stated intent; do not force a formal “learning objective” into a format that does not need one.

### N4 — Logical structure & progression

Look for dependencies introduced after they are needed, abrupt topic jumps, circular explanations, lists without hierarchy and conclusions that do not follow from the preceding material. A deliberate reveal is acceptable when the audience remains oriented.

### N5 — Explanation & teaching clarity

A clear explanation answers the relevant “what,” “how” and “why.” It should distinguish mechanism from correlation, definition from example, and simplification from literal fact. Reward useful mental models, not jargon density.

### N6 — Examples, analogies & application

Check the mapping, not just the presence of an analogy. If the example carries the explanation, its limitations should be stated where necessary. A concrete case should illustrate the principle rather than repeat the same abstraction with different words.

### N7 — Cognitive load & information density

Assess novelty per beat, terminology load, prerequisite count, number density and amount of inference demanded from the audience. Dense material can still score highly when it is chunked, signposted and supported by examples. Do not use word count alone as a proxy.

### N8 — Storytelling & narrative momentum

For an explainer, the “story” may be a problem being solved, a mechanism being uncovered or a misconception being corrected. Do not penalize a concise tutorial for not having character drama. Penalize flat sequencing when stronger progression is needed for the format.

### N9 — Verbal personality & audience rapport

Judge the language, framing and point of view—not the narrator's vocal timbre, energy or performance. Personality may be dry, restrained, playful, warm, direct or serious. Fit matters more than one preferred style.

### N10 — Conceptual pacing & beat rhythm

This is not speaking rate. A speaker can speak slowly while still introducing ideas too rapidly, or speak quickly while explaining one idea clearly. Evaluate how much conceptual work each beat asks the listener to do and whether the narration defines, illustrates or reinforces concepts before moving on.

### N11 — Accuracy, qualification & source fidelity

Do not claim a statement is false simply because the supplied material does not support it. Use precise labels: contradicted, unsupported, overstated, underqualified, internally inconsistent or unverified. Mark the dimension `not_assessed` when a meaningful source check is required but no adequate source material is available. For purely fictional/poetic work, it may be `not_applicable` if factual fidelity is genuinely irrelevant.

### N12 — Synthesis, payoff & closure

A final summary, changed perspective, resolved question or practical takeaway can provide closure. A CTA is optional and should not be required for a high score.

## Critical failure overrides

A critical failure is reserved for a defect that makes the piece materially misleading, unusable or release-blocking. Examples:

- A central teaching claim directly contradicts a supplied authoritative source and materially changes the meaning.
- The piece's core conclusion does not follow from its own explanation and is likely to leave the audience with a materially wrong mental model.
- The opening promises a result or answer that the piece does not deliver, in a way that materially misleads the audience.
- A missing or corrupted narrative section makes the central explanation impossible to follow.
- A high-stakes instruction is materially unsafe or dangerously unqualified based on available trusted source material.

Do not trigger a critical override for ordinary rough writing, a weak joke, missing CTA, an unverified claim or a merely imperfect hook. Explain evidence and confidence. If the claim has not been checked, it is not a verified critical factual failure.

## Severity guide for findings

- `critical`: release-blocking or materially misleading communication defect.
- `major`: substantially harms comprehension, trust, narrative coherence or audience engagement.
- `moderate`: noticeable weakness with a meaningful improvement path.
- `polish`: small refinement or optional enhancement.
