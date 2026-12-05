# Personality, hooks and endings

Motion Lab films should feel made by someone, not generated. Three things carry that: a recognisable **personality**, an **opening that earns the next ten seconds**, and an **ending worth sending**. This file is the handbook; the rules are in the story-writer rulebook (3.0, 3.3, 3.7), the data in `specs/personalities.json` and `specs/hook-formulas.json` (`mechanisms`), the checks in `src/pipeline/direction.py`.

## 1. Personality

Every film has one, recorded in `brief.json` `voice.personality` and in `qa/story-review.json` `personality`.

- **Default: `curious-wit`.** Curious and intellectually engaging; playful and witty; slightly cheeky and occasionally unexpected; confident without arrogance; conversational, not academic; entertaining without costing accuracy.
- **Brands and series keep their own** and the audience learns it: `sinew-coach` (fitness, Tibi reacts), `storyteller-reverent` (myths: no humour at all), `measured-newsroom`, `chronicler`. Do not force one narrator onto unrelated brands.
- **It shows up everywhere**, not only in the script: word choice and humour; analogies and visual metaphors; the character's expressions and reactions; pacing (a beat of silence after the punchline); one small sound accent; the hook and the payoff.
- **Humour has a ceiling per personality** (`humour_ceiling`). Tragedy, suffering, sensitive subjects and sacred traditions are always `none`. A joke never replaces the explanation, and accuracy is never traded for it.

## 2. The opening

The goal is not to introduce the subject; it is to make someone stop scrolling and need the next beat.

**Three directions, genuinely different—presented as options before starting (`MGL-001`).** For every brief write three hook directions that differ in *mechanism* (`specs/hook-formulas.json` `mechanisms`: unexpected fact, contradiction, relatable situation, unusual comparison, surprising demonstration, counterintuitive claim, provocative question, cold open, visual gag), not three rewordings. Each records: the spoken line, the card, the **visual event** of the first seconds, the first sound, the curiosity gap, the promise the film keeps, and the personality moment. **Present these options to the human for selection before starting production**, then record the chosen option and `hook.chosen_why`. `studio.py hook score` is one signal (a lint for preambles, vagueness and slow openings; it does not predict views). `studio.py direction <slug>` checks the record is complete and that the directions really differ.

**Each hook needs:** an immediate attention-grabbing moment; a clear curiosity gap or tension; a distinct personality; a visual event that supports the line (the opening picture is interesting by itself); a promise the video delivers. The existing gates stay: **Truth** (the payoff delivers; no fabricated statistic, no exaggeration), **Pull**, **Clear** (read cold, every noun, number and unit has its referent).

**Stock openers are not banned but cannot be the default:** "Did you know", "Have you ever wondered", "What if I told you", "In today's video", "Imagine a world" are flagged by the hook lint.

**Platform-aware.** Short: Hook, Explanation, Payoff, with the visual hook in frame 1. Mid: Hook, Context, Explanation, Demonstration, Conclusion. Long: a strong opening, chapters, and a *meaningful re-hook per chapter* (a new question or surprise, not a recap); no title card before the hook.

**The visual hook** (`storyboard.json` `visual_hook`: `event`, `supports`, `character`, `sound`, `first_second`): an unexpected character action, a before/after, an object behaving oddly, a dramatic close-up, an animated contradiction. Narrator, character, camera and sound work as one.

## 3. Shareable

The viewer leaves with something worth passing on: a counterintuitive fact, a memorable explanation, a useful demonstration, a surprising conclusion, a good comparison, a moment that is simply entertaining. The story review's `goal.share_reason` names who sends it to whom and why; do not promise virality, optimise for originality, retention, clarity and memorability.

## 4. The ending

Craft the closing moment so the ending feels **magical** and resonant (`MGL-006`), landing cleanly with the final visual event and a supporting audio bed rather than fading out flatly. Recorded in `qa/story-review.json` `ending`: a memorable **takeaway**; a **callback** to the opening where it fits (the opening object or line returns changed); a satisfying, magical resolution; readable **references and credits** (`Studio.comp.endCard` for the title and lines; sources at reading size, not a wall of links); a **branded end card**. An ending that is a list of source links is unfinished.

## 5. Review

`qa/creative-review.json` (new films) adds five criteria to the twelve: `hook_and_personality`, `composition_variety`, `camera_and_transitions`, `mechanism_shown`, `ending_and_share`. Older reviews keep their own list (a review file carries its criteria). For fitness films, anatomical accuracy remains a critical failure needing human review (`fitness-qa`).
