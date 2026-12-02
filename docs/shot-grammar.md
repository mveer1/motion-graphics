# Shot grammar: directing a Motion Lab film

Why this exists. The review of `lifting-faster-runner` (2026-11-28) found one layout repeated for six minutes: runner on the left, a big card on the right, track and fence behind, captions below. The pipeline could make every scene move (the anti-laziness mandate) but nothing made the scenes *differ*. The shot grammar is the vocabulary and the checks that fix that. The table is `specs/shot-grammar.json` (single source of truth); the runtime is `src/studio/studio-motion.js` (runtime 1.19.0); the checker is `src/pipeline/direction.py`.

**Status.** Every technique below is `experimental`: runtime-tested in headless Chrome (`tests/studio-runtime/direction-techniques.html`, 67 checks) and never rendered through HyperFrames on the render host. Do not mark one approved without that evidence (`workspace-steward`, approval policy).

## 1. Decide per scene, in the storyboard

Every scene of a film that uses the grammar carries:

```json
"shot": {
  "archetype": "extreme-close-up",
  "size": "extreme-close-up",
  "view": "side",
  "camera": {"technique": "push-in", "target": "#achilles", "why": "the tendon is the point"},
  "subject": {"what": "the Achilles tendon stretching", "position": "full"},
  "character": {"present": false},
  "change_from_previous": "from the whole runner to the one tendon the next sentence is about"
},
"mechanism": {"steps": ["foot lands", "ankle flexes", "calf pulls", "tendon stretches", "energy stored", "tendon recoils", "push-off"],
              "understand": "the tendon returns energy, so stiffness matters"},
"transition_out": {"type": "zoom-through", "continuity": "the tendon becomes the next scene's spring"}
```

The film also carries `visual_hook` (the opening picture) at the top level. The story-writer writes these; the visual director realises them.

### Composition archetypes (10)
hero, character-led, extreme-close-up, split-screen, full-screen-typography, full-screen-visualization, layered-infographic, timeline, process-visualization, cinematic-wide. Each has a subject rule, a character rule and a negative-space rule in the spec. **The narrative picks the archetype; there is no rotation.** A new archetype is a signal that the story changed (a new mechanism, a comparison, the payoff).

### Shot sizes and views
wide, medium, close-up, extreme-close-up. Views: front, side, back, three-quarter (3D only), top-down. The 2D Tibi has front, side, back, top and above; three-quarter needs the 3D Tibi or a 3D plate.

### Character use
A character appears only where it contributes: `actor` (does the thing), `guide`, `reactor`. `decor` (present, doing nothing) is flagged. Anatomy and mechanism scenes usually have no full character.

## 2. Camera techniques (`Studio.space.shot`)

| id | for | notes |
|---|---|---|
| push-in | focus on a detail | `focus` element is framed; scale x1.2 at intensity 1 |
| pull-back | reveal the whole | starts tight on `focus` (or on the camera state a previous move left) |
| pan | move attention between subjects | `bleed` scales just enough that no edge shows |
| track | follow a mover | the mover's tweens must be added first; measured at build time |
| dolly | perceived depth | needs three or more `data-depth` layers |
| parallax | separate fore- and background | gain 2.2 by default |
| orbit | another perspective | sine in-out arc, a little bank |
| whip-pan | energetic jump | 0.34 s with a blur peak; not under a key term |
| zoom-through | travel into a concept | pair with the `zoom-through`/`push-through` transition |
| match-move | continue across a cut | `from` = the previous stage |
| focus-shift | transfer attention | blur and dim the other layers |
| hold | a *deliberate* still | `Studio.space.hold(tl, stage, at, {why})`: recorded with its reason |

All share one camera state (`stage.__studioCam`) with `Studio.space.camera`, `panTo` and `tour`, so moves chain: a push-in after a pan continues from where the pan stopped. Parameters (start/end state, scale, direction, duration, ease, intensity, focus, parallax `depth`) are in the spec, with timing, requirements, failure modes and an example per technique. Parallax gain: layer factor `k0` becomes `0.7 * (k0/0.7)^gain` (0 = one flat plane, 1 = the epic-design spread, above 1 exaggerated, never reversed).

**Direct, do not decorate.** A camera move must emphasise, reveal progressively, follow a character, add depth, improve variety or connect scenes. A strong still composition is allowed: declare it with `hold`. Do not move the camera to meet a quota.

## 3. Transitions

Existing: crossfade, wipe, push, iris, shape-cover, liquid, flash, dip, bloom, cut. New or newly reachable through `Studio.transition(tl, out, in, at, {type, ...})` (kebab-case ids as in `transition_out.type`):

match-cut, **push-through**, zoom-through (now with a focal point), **pan**, **parallax-wipe**, shared-element, **shape-morph**, **scene-reveal**, **cut-on-action**, **cinematic-dissolve**.

A transition carries meaning (a runner moves across the frame and reveals the next environment; a chart zooms into one data point which becomes an object; an anatomical close-up pulls back into the full-body demonstration) or it is a cut. Never a whoosh on an educational dissolve. Each preset's purpose, parameters, timing, needs, failure modes, example and status are in the spec.

## 4. Data and type

Charts are motion: `Studio.comp.dataStory` (bars grow one by one, `highlight` dims everything but the key result and counts a big number, `morphTo` turns one dataset into the next; line charts are `Studio.comp.animatedChart`). Lead with the result, then the detail. One scene, one primary idea. Statistics are monuments (`Studio.comp.monumentStat`), chart labels stay at or above the style template's label floor, and whitespace is part of the design. Design for the delivered video at phone size, not for a desktop screenshot.

## 5. The checks (evidence, not taste)

`python scripts/studio.py direction <slug>` (also run by `studio.py validate` under "direction:", and by `motion-qa.py project`) reads the storyboard and reports, with the evidence in each line:

- more than 2 scenes in a row with the same archetype; one archetype over 45% of the shot time; too few distinct archetypes or sizes for the form;
- the same subject placement or shot size in a row (the runner-left/card-right template);
- the same camera move in a row; three scenes in a row with no camera and no declared `hold`; a `hold` with no `why`;
- the character in over 60% of scenes, or present as `decor`;
- a `process-visualization` with fewer than three `mechanism.steps`;
- a long film that does not change composition at least twice in any 90 s;
- the same transition on more than 2 exits in a row, or over 50% of all transitions.

`src/pipeline/direction.py` also carries a cheap frame supplement (`dhash`, `frame_similarity`: adjacent scenes whose frames hash within 6 of 64 bits) for a human to follow up. No model is called. A finding is a lead: only a person looking at frames can say whether a composition is good.

## 6. Hooks, personality, ending

See `docs/personality-and-hooks.md`.
