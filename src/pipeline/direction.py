"""Direction QA: does a film look and sound directed, or like one template repeated?

The shot grammar lives in specs/shot-grammar.json (camera techniques, transitions, composition archetypes, shot sizes,
repetition limits); the handbook is docs/shot-grammar.md. A storyboard scene carries `shot` ({archetype, size, view,
camera, subject, character}), `mechanism` and `transition_out`; a story review carries `personality`, `hook.directions`,
`visual_hook` and `ending`. This module reads those and reports evidence-based warnings. It is deterministic and cheap:
metadata first, with an optional frame-hash supplement (`frame_similarity`) for adjacent scenes that look alike. It never
calls a model, and it cannot judge artistic quality: every finding is a lead for the reviewer, never a verdict.

Used by `studio.py validate` ("direction:"), `studio.py direction <slug>` and `motion-qa.py project`
(class `objective`, see `findings_for_qa`); tests/test-direction.py covers it.

Findings are (level, message): 'warn' (a rule broken, with the evidence in the message) or 'note' (information).
Errors are never raised here; schema validity is the spec's job.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parents[2]
SPEC_PATH = ROOT / "specs" / "shot-grammar.json"
PERSONALITIES_PATH = ROOT / "specs" / "personalities.json"
HOOKS_PATH = ROOT / "specs" / "hook-formulas.json"

Finding = Tuple[str, str]

MIN_DIRECTIONS = 3
DIRECTION_FIELDS = ("mechanism", "line", "visual_event", "curiosity_gap", "promise", "personality_moment")


def load_spec(path: Path = SPEC_PATH) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def load_personalities(path: Path = PERSONALITIES_PATH) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def hook_mechanism_ids(path: Path = HOOKS_PATH) -> List[str]:
    return [m["id"] for m in json.loads(path.read_text(encoding="utf-8")).get("mechanisms", [])]


def _scenes(sb: Dict[str, Any]) -> List[Dict[str, Any]]:
    return sorted(sb.get("scenes", []), key=lambda s: s.get("start_sec", 0))


def _canon_type(video_type: Optional[str]) -> Optional[str]:
    return {"reel": "short", "long-reel": "mid", "youtube": "long"}.get(video_type or "", video_type)


def _runs(values: Sequence[Optional[str]]) -> List[Tuple[str, int, int]]:
    """(value, first index, length) of each run of equal non-empty values."""
    out: List[Tuple[str, int, int]] = []
    i = 0
    while i < len(values):
        v = values[i]
        j = i
        while j + 1 < len(values) and values[j + 1] == v:
            j += 1
        if v:
            out.append((v, i, j - i + 1))
        i = j + 1
    return out


def _label(scenes: List[Dict[str, Any]], i: int, n: int) -> str:
    return scenes[i]["id"] if n == 1 else f"{scenes[i]['id']}..{scenes[i + n - 1]['id']}"


def _shot(scene: Dict[str, Any]) -> Dict[str, Any]:
    return scene.get("shot") or {}


# --------------------------------------------------------------------------- storyboard: metadata and repetition
def check_storyboard_direction(sb: Dict[str, Any], video_type: Optional[str], spec: Optional[Dict[str, Any]] = None) -> List[Finding]:
    spec = spec or load_spec()
    lim = spec["limits"]
    vt = _canon_type(video_type)
    scenes = _scenes(sb)
    out: List[Finding] = []
    if not scenes:
        return out
    shots = [_shot(s) for s in scenes]
    have = [bool(s) for s in shots]
    if not any(have):
        out.append(("note", "no scene carries `shot` metadata, so composition, shot-size and camera repetition cannot be checked "
                            "(specs/shot-grammar.json, docs/shot-grammar.md)"))
        return out + _transition_findings(scenes, lim, spec)
    missing = [s["id"] for s, h in zip(scenes, have) if not h]
    if missing:
        out.append(("warn", f"{len(missing)} scene(s) have no `shot`: {', '.join(missing[:6])}{'...' if len(missing) > 6 else ''}; "
                            "repetition checks skip them"))

    arch = [s.get("archetype") for s in shots]
    size = [s.get("size") for s in shots]
    cam = [(s.get("camera") or {}).get("technique") for s in shots]
    pos = [(s.get("subject") or {}).get("position") for s in shots]
    n_run = lim["adjacent_same_archetype_run_max"]

    # repeated composition archetype in a row
    for v, i, n in _runs(arch):
        if n > n_run:
            out.append(("warn", f"repeated composition: {n} scenes in a row use '{v}' ({_label(scenes, i, n)}); more than {n_run} reads as one template. "
                                "Change the archetype where the story changes (specs/shot-grammar.json composition_archetypes)"))
    # share of one archetype
    labelled = [a for a in arch if a]
    if len(labelled) >= lim["min_scenes_for_share_checks"]:
        dur = {}
        total = 0.0
        for s, a in zip(scenes, arch):
            if a:
                d = max(0.0, s["end_sec"] - s["start_sec"])
                dur[a] = dur.get(a, 0.0) + d
                total += d
        for a, d in sorted(dur.items(), key=lambda kv: -kv[1]):
            if total and d / total > lim["archetype_share_max"]:
                out.append(("warn", f"one archetype dominates: '{a}' fills {d / total:.0%} of the shot time ({d:.0f} s of {total:.0f} s); limit {lim['archetype_share_max']:.0%}"))
        want = (lim["min_distinct_archetypes"] or {}).get(vt or "")
        if want and len(set(labelled)) < want:
            out.append(("warn", f"only {len(set(labelled))} distinct composition archetype(s) in a {vt} film (at least {want}): {', '.join(sorted(set(labelled)))}"))
        wsz = (lim["min_distinct_sizes"] or {}).get(vt or "")
        sizes = [x for x in size if x]
        if wsz and len(set(sizes)) < wsz:
            out.append(("warn", f"shot sizes barely vary: {', '.join(sorted(set(sizes))) or 'none'} (at least {wsz} distinct in a {vt} film)"))
    # repeated subject placement (the runner-left / card-right template)
    for v, i, n in _runs(pos):
        if n > lim["same_subject_position_run_max"]:
            out.append(("warn", f"repeated character/subject placement: '{v}' in {n} scenes in a row ({_label(scenes, i, n)}); move the subject, change scale, or let the composition follow the story"))
    # shot size run
    for v, i, n in _runs(size):
        if n > lim["same_subject_position_run_max"] + 1:
            out.append(("warn", f"{n} scenes in a row at the same shot size '{v}' ({_label(scenes, i, n)}); vary the scale to mark narrative changes"))
    # camera: repeated technique, long stretches with none
    for v, i, n in _runs(cam):
        if v not in ("none", "hold") and n > lim["same_camera_technique_run_max"]:
            out.append(("warn", f"the same camera move '{v}' in {n} scenes in a row ({_label(scenes, i, n)}): a tic, not direction"))
    run = 0
    for i, c in enumerate(cam):
        if have[i] and (c in (None, "none")):
            run += 1
            if run == lim["camera_none_run_max"] + 1:
                out.append(("warn", f"{run} scenes in a row with no camera movement and no deliberate hold (ending {scenes[i]['id']}); "
                                    "move the camera where it helps, or mark a strong still shot as 'hold' with a reason"))
        else:
            run = 0
    for s, sh in zip(scenes, shots):
        c = sh.get("camera") or {}
        if c.get("technique") == "hold" and not str(c.get("why") or "").strip():
            out.append(("warn", f"{s['id']}: a 'hold' camera needs `why` (a deliberate static shot is a choice with a reason)"))
    # character use
    carriers = [(s, sh.get("character")) for s, sh in zip(scenes, shots) if sh.get("character")]
    if carriers:
        present = [s for s, c in carriers if c.get("present")]
        if len(carriers) >= lim["min_scenes_for_share_checks"] and len(present) / len(carriers) > lim["character_scene_share_max"]:
            out.append(("warn", f"the character is in {len(present)} of {len(carriers)} shot scenes ({len(present) / len(carriers):.0%}); limit {lim['character_scene_share_max']:.0%}. Use the character only where it contributes"))
        for s, c in carriers:
            if c.get("present") and c.get("role") == "decor":
                out.append(("warn", f"{s['id']}: the character is present as 'decor' (background decoration); give it a job or take it out"))
            if c.get("present") and not c.get("role"):
                out.append(("note", f"{s['id']}: character present without a role (actor, guide or reactor)"))
    # an archetype that carries a rule of its own
    for s, sh in zip(scenes, shots):
        a = sh.get("archetype")
        steps = (s.get("mechanism") or {}).get("steps") or []
        if a == "process-visualization" and len(steps) < 3:
            out.append(("warn", f"{s['id']}: a process-visualization needs `mechanism.steps` with at least three states ({len(steps)} given); the process itself must be animated, not labelled"))
        if a == "character-led" and not (sh.get("character") or {}).get("present"):
            out.append(("warn", f"{s['id']}: archetype character-led but no character is marked present"))
        if a == "split-screen" and not (sh.get("subject") or {}).get("what"):
            out.append(("note", f"{s['id']}: a split-screen should name both panels in subject.what"))
        if sh and not (sh.get("subject") or {}).get("what") and a not in ("full-screen-typography",):
            out.append(("note", f"{s['id']}: no `subject.what`: the primary visual subject is not named"))
    # a long film must change composition inside every window
    if vt == "long" and len(labelled) >= lim["min_scenes_for_share_checks"]:
        win, need = lim["long_form_window_sec"], lim["long_form_min_archetypes_per_window"]
        end = scenes[-1]["end_sec"]
        t = 0.0
        while t < end - win / 2:
            names = {a for s, a in zip(scenes, arch) if a and s["start_sec"] < t + win and s["end_sec"] > t}
            if len(names) < need:
                out.append(("warn", f"{t:.0f}-{min(end, t + win):.0f} s: {len(names)} composition archetype ({', '.join(sorted(names)) or 'none'}) across {win:.0f} s; a long film changes composition at least {need} times in any {win:.0f} s"))
            t += win
    return out + _transition_findings(scenes, lim, spec)


def _transition_findings(scenes: List[Dict[str, Any]], lim: Dict[str, Any], spec: Dict[str, Any]) -> List[Finding]:
    out: List[Finding] = []
    types = [((s.get("transition_out") or {}).get("type")) for s in scenes[:-1]]
    real = [t for t in types if t and t not in ("none", "hold-end")]
    for v, i, n in _runs(types):
        if v not in ("none", "hold-end", "cut") and n > lim["same_transition_run_max"]:
            out.append(("warn", f"the same transition '{v}' on {n} scene exits in a row ({_label(scenes, i, n)}); a transition carries meaning or it is filler"))
    if len(real) >= lim["min_scenes_for_share_checks"]:
        for v in sorted(set(real)):
            if v not in ("cut",) and real.count(v) / len(real) > lim["same_transition_share_max"]:
                out.append(("warn", f"'{v}' is {real.count(v) / len(real):.0%} of all transitions ({real.count(v)} of {len(real)}); limit {lim['same_transition_share_max']:.0%}"))
    for s in scenes[:-1]:
        t = s.get("transition_out") or {}
        if t.get("type") in ("match-cut", "shared-element", "shape-morph", "cut-on-action") and not str(t.get("continuity") or "").strip():
            out.append(("note", f"{s['id']}: transition '{t['type']}' should say what carries the eye across (`continuity`)"))
    return out


# --------------------------------------------------------------------------- story review: hook directions, personality, ending
def _rulebook_at_least(review: Dict[str, Any], want: Tuple[int, int, int]) -> bool:
    try:
        return tuple(int(x) for x in str(review.get("rulebook_version", "0")).split(".")[:3]) >= want
    except ValueError:
        return False


def check_story_direction(review: Dict[str, Any], brief: Optional[Dict[str, Any]] = None, storyboard: Optional[Dict[str, Any]] = None) -> List[Finding]:
    """Hook directions, visual hook, personality and ending as the story-writer recorded them (rulebook 3.0, 3.3, 3.9). A story
    signed off under an older rulebook (before 1.6.0) did not have these fields: its findings are notes, not warnings."""
    findings = _story_direction(review, brief, storyboard)
    if _rulebook_at_least(review, (1, 6, 0)):
        return findings
    return [("note", "(story signed under rulebook < 1.6.0) " + m) for _, m in findings]


def _story_direction(review: Dict[str, Any], brief: Optional[Dict[str, Any]], storyboard: Optional[Dict[str, Any]]) -> List[Finding]:
    out: List[Finding] = []
    mech_ids = set(hook_mechanism_ids())
    pers_ids = {p["id"] for p in load_personalities()["personalities"]}
    hook = review.get("hook") or {}
    dirs = hook.get("directions") or []
    if not dirs:
        out.append(("warn", "story review has no `hook.directions`: write three genuinely different hook directions (different mechanisms), choose one and record why (specs/hook-formulas.json directions_rule)"))
    else:
        if len(dirs) < MIN_DIRECTIONS:
            out.append(("warn", f"{len(dirs)} hook direction(s) recorded; at least {MIN_DIRECTIONS} different ones are required"))
        mechs = [d.get("mechanism") for d in dirs]
        bad = [m for m in mechs if m and m not in mech_ids]
        if bad:
            out.append(("warn", f"hook direction mechanism(s) not in specs/hook-formulas.json mechanisms: {', '.join(bad)}"))
        if len({m for m in mechs if m}) < min(len(dirs), MIN_DIRECTIONS):
            out.append(("warn", f"hook directions share a mechanism ({', '.join(str(m) for m in mechs)}): three rewordings are one direction"))
        for i, d in enumerate(dirs, 1):
            gaps = [f for f in DIRECTION_FIELDS if not str(d.get(f) or "").strip()]
            if gaps:
                out.append(("warn", f"hook direction {i} lacks: {', '.join(gaps)}"))
        chosen = [d for d in dirs if d.get("chosen")]
        if len(chosen) != 1:
            out.append(("warn", f"exactly one hook direction must be marked chosen ({len(chosen)} are)"))
        if not str(hook.get("chosen_why") or "").strip():
            out.append(("warn", "no `hook.chosen_why`: record why the strongest direction was chosen"))
    vh = (storyboard or {}).get("visual_hook") or review.get("visual_hook")
    if not vh:
        out.append(("warn", "no visual hook: the opening picture is not planned (`visual_hook` in storyboard.json: a visual event that supports the spoken line, not a title card)"))
    pers = review.get("personality") or {}
    bp = ((brief or {}).get("voice") or {}).get("personality")
    pid = pers.get("id") or bp
    if not pid:
        out.append(("warn", "no personality recorded (`personality.id` in the story review or `voice.personality` in the brief; specs/personalities.json)"))
    elif pid not in pers_ids:
        out.append(("warn", f"personality '{pid}' is not in specs/personalities.json"))
    elif bp and pers.get("id") and bp != pers["id"]:
        out.append(("warn", f"brief voice.personality '{bp}' differs from the story review's '{pers['id']}'"))
    if pid in pers_ids:
        ceiling = next(p for p in load_personalities()["personalities"] if p["id"] == pid)["humour_ceiling"]
        humour = ((brief or {}).get("voice") or {}).get("humour")
        order = ["none", "dry", "light", "playful", "cheeky"]
        if humour and order.index(humour) > order.index(ceiling):
            out.append(("warn", f"humour '{humour}' is above the ceiling '{ceiling}' of personality '{pid}'"))
    end = review.get("ending") or {}
    if not end:
        out.append(("warn", "no `ending` recorded: the closing takeaway, the callback to the opening, and the end card/credits are planned with the story"))
    else:
        for f in ("takeaway", "callback", "end_card"):
            if not end.get(f):
                out.append(("warn", f"ending lacks `{f}`"))
    return out


# --------------------------------------------------------------------------- cheap frame supplement
def dhash(gray: Sequence[Sequence[float]], size: int = 8) -> int:
    """Difference hash of a grayscale image given as rows of floats (any size >= size+1 x size): 64 bits at the default size."""
    h, w = len(gray), len(gray[0])
    bits = 0
    for r in range(size):
        y = min(h - 1, int((r + 0.5) * h / size))
        for c in range(size):
            x0 = min(w - 1, int((c + 0.5) * w / (size + 1)))
            x1 = min(w - 1, int((c + 1.5) * w / (size + 1)))
            bits = (bits << 1) | (1 if gray[y][x0] > gray[y][x1] else 0)
    return bits


def hamming(a: int, b: int) -> int:
    return bin(a ^ b).count("1")


def frame_similarity(hashes: Dict[str, int], order: Sequence[str], threshold: int = 6) -> List[Finding]:
    """Adjacent scenes whose representative frames hash within `threshold` bits (of 64) look alike. A supplement to the
    metadata checks: layout-level similarity only, and a lead for a human look, not proof."""
    out: List[Finding] = []
    for a, b in zip(order, order[1:]):
        if a in hashes and b in hashes:
            d = hamming(hashes[a], hashes[b])
            if d <= threshold:
                out.append(("warn", f"scenes {a} and {b} look alike (frame hash distance {d}/64, threshold {threshold}): check they are not the same composition"))
    return out


def findings_for_qa(findings: Iterable[Finding]) -> List[Dict[str, str]]:
    """motion-qa.py shape: {severity, class: 'objective', message}."""
    return [{"severity": "warning" if lvl == "warn" else "info", "class": "objective", "message": msg} for lvl, msg in findings]
