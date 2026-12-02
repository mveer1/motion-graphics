#!/usr/bin/env python3
"""
tests/test-direction.py
Direction layer: specs/shot-grammar.json, specs/personalities.json, hook mechanisms, the storyboard `shot` schema and
src/pipeline/direction.py (metadata checks, repetition detection, hook directions, frame hash). Pure Python, no browser.
The runtime half is tests/studio-runtime/direction-techniques.html (run by tests/test-studio-runtime.py).
"""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src" / "pipeline"))
import direction as DR  # noqa: E402
import hooks  # noqa: E402

SPEC = DR.load_spec()


def scene(i, start, end, archetype=None, size="medium", pos=None, cam=None, char=None, tr="crossfade", **kw):
    s = {"id": f"s{i}", "start_sec": start, "end_sec": end, "transition_out": {"type": tr}}
    if archetype:
        shot = {"archetype": archetype, "size": size, "subject": {"what": "x", **({"position": pos} if pos else {})}}
        if cam:
            shot["camera"] = {"technique": cam, **kw.pop("camera_extra", {})}
        if char:
            shot["character"] = char
        s["shot"] = shot
    s.update(kw)
    return s


def film(arches, **kw):
    return {"scenes": [scene(i + 1, i * 10, i * 10 + 10, a, **kw) for i, a in enumerate(arches)]}


def warns(findings, needle):
    return [m for lvl, m in findings if lvl == "warn" and needle in m]


class TestSpecs(unittest.TestCase):
    def test_ids_are_unique_and_complete(self):
        cams = [c["id"] for c in SPEC["camera_techniques"]]
        self.assertEqual(len(cams), len(set(cams)))
        for need in ("push-in", "pull-back", "pan", "track", "dolly", "parallax", "orbit", "whip-pan", "zoom-through", "match-move", "focus-shift"):
            self.assertIn(need, cams)
        trans = [t["id"] for t in SPEC["transitions"]]
        for need in ("match-cut", "push-through", "zoom-through", "pan", "parallax-wipe", "shared-element", "shape-morph", "scene-reveal", "cut-on-action", "cinematic-dissolve"):
            self.assertIn(need, trans)
        self.assertEqual(len({a["id"] for a in SPEC["composition_archetypes"]}), 10)

    def test_every_technique_documents_what_the_brief_requires(self):
        for c in SPEC["camera_techniques"] + SPEC["transitions"]:
            for k in ("purpose", "use_when", "api", "parameters", "timing", "needs", "failure_modes", "example", "status"):
                self.assertTrue(c.get(k), f"{c['id']}: {k}")
            self.assertEqual(c["status"], "experimental", f"{c['id']}: no render-host evidence yet, so it cannot be approved")

    def test_schema_enums_match_the_spec(self):
        sb = json.loads((ROOT / "specs" / "storyboard-spec.json").read_text())
        shot = sb["definitions"]["scene"]["properties"]["shot"]["properties"]
        self.assertEqual(set(shot["archetype"]["enum"]), {a["id"] for a in SPEC["composition_archetypes"]})
        self.assertEqual(set(shot["size"]["enum"]), {s["id"] for s in SPEC["shot_sizes"]})
        self.assertEqual(set(shot["view"]["enum"]), {v["id"] for v in SPEC["views"]})
        self.assertEqual(set(shot["camera"]["properties"]["technique"]["enum"]) - {"none"}, {c["id"] for c in SPEC["camera_techniques"]})
        tr = set(sb["definitions"]["scene"]["properties"]["transition_out"]["properties"]["type"]["enum"])
        self.assertTrue({t["id"] for t in SPEC["transitions"]} <= tr, "every transition preset is valid in transition_out.type")
        self.assertTrue(set(SPEC["existing_transitions"]["ids"]) <= tr)

    def test_runtime_implements_every_documented_api(self):
        js = (ROOT / "src" / "studio" / "studio-motion.js").read_text(encoding="utf-8")
        for c in SPEC["camera_techniques"]:
            if c["id"] == "hold":
                self.assertIn("SP.hold = function", js)
            else:
                self.assertIn(f"case '{c['id']}'", js, f"camera technique {c['id']} is not in SP.shot")
        for t in SPEC["transitions"]:
            camel = re.sub(r"-([a-z])", lambda m: m.group(1).upper(), t["id"])
            self.assertIn(f"type === '{camel}'", js, f"Studio.transition does not dispatch {t['id']}")

    def test_personalities_and_mechanisms(self):
        pers = DR.load_personalities()
        ids = {p["id"] for p in pers["personalities"]}
        self.assertIn(pers["default"], ids)
        for p in pers["personalities"]:
            self.assertIn(p["humour_ceiling"], ("none", "dry", "light", "playful", "cheeky"))
        for p in pers["personalities"]:
            if p["id"] in ("storyteller-reverent", "measured-newsroom"):
                self.assertEqual(p["humour_ceiling"], "none", "sacred and news subjects take no jokes")
        formulas = {f["id"] for f in hooks.load_formulas()}
        mech = json.loads((ROOT / "specs" / "hook-formulas.json").read_text())["mechanisms"]
        self.assertGreaterEqual(len(mech), 9)
        for m in mech:
            self.assertTrue(set(m["formulas"]) <= formulas, f"mechanism {m['id']} names an unknown formula")

    def test_new_stock_openers_are_flagged(self):
        for line in ("What if I told you sleep is a debt?", "Imagine a world with no gravity", "Did you know cats purr?"):
            r = hooks.score_hook(line)
            self.assertTrue(any("stock" in str(x) for x in r.get("flags", r.get("issues", []))) or "stock" in json.dumps(r), line)


class TestRepetition(unittest.TestCase):
    def test_template_film_is_flagged(self):
        # the lifting-faster-runner shape: one layout, runner left, a card right, for the whole film
        sb = film(["character-led"] * 8, pos="left", size="medium", camera_extra={}, cam=None)
        f = DR.check_storyboard_direction(sb, "mid")
        self.assertTrue(warns(f, "repeated composition"))
        self.assertTrue(warns(f, "one archetype dominates"))
        self.assertTrue(warns(f, "repeated character/subject placement"))
        self.assertTrue(warns(f, "same shot size"))
        self.assertTrue(warns(f, "no camera movement"))
        self.assertTrue(warns(f, "distinct composition archetype"))
        self.assertTrue(warns(f, "same transition 'crossfade'") or warns(f, "'crossfade' is"))

    def test_varied_film_is_quiet(self):
        arch = ["hero", "character-led", "extreme-close-up", "full-screen-typography", "split-screen", "process-visualization", "full-screen-visualization", "cinematic-wide"]
        size = ["wide", "medium", "extreme-close-up", "close-up", "medium", "close-up", "medium", "wide"]
        pos = ["center", "left", "full", "center", "full", "right", "full", "bottom"]
        cams = ["push-in", "track", "none", "hold", "pan", "dolly", "none", "pull-back"]
        trs = ["match-cut", "pan", "cut", "dip", "zoom-through", "crossfade", "cut-on-action", "cinematic-dissolve"]
        scenes = []
        for i in range(8):
            s = scene(i + 1, i * 10, i * 10 + 10, arch[i], size[i], pos[i], cams[i], {"present": arch[i] in ("character-led",), "role": "actor"} if arch[i] == "character-led" else None, trs[i])
            if cams[i] == "hold":
                s["shot"]["camera"]["why"] = "the number is the picture"
            if arch[i] == "process-visualization":
                s["mechanism"] = {"steps": ["a", "b", "c"]}
            if trs[i] in ("match-cut", "cut-on-action"):
                s["transition_out"]["continuity"] = "the swing continues"
            scenes.append(s)
        f = DR.check_storyboard_direction({"scenes": scenes}, "mid")
        self.assertEqual([m for lvl, m in f if lvl == "warn"], [])

    def test_hold_needs_a_reason_and_decor_is_flagged(self):
        sb = film(["hero", "character-led", "hero"], cam="hold", char={"present": True, "role": "decor"})
        f = DR.check_storyboard_direction(sb, "short")
        self.assertTrue(warns(f, "'hold' camera needs `why`"))
        self.assertTrue(warns(f, "'decor'"))

    def test_process_needs_three_states(self):
        sb = film(["process-visualization"])
        sb["scenes"][0]["mechanism"] = {"steps": ["foot lands", "ankle flexes"]}
        self.assertTrue(warns(DR.check_storyboard_direction(sb, "short"), "at least three states"))

    def test_character_share_and_long_form_window(self):
        sb = film(["character-led"] * 4 + ["hero"] * 4, char={"present": True, "role": "actor"})
        f = DR.check_storyboard_direction(sb, "mid")
        self.assertTrue(warns(f, "the character is in 8 of 8"))
        long_sb = {"scenes": [scene(i + 1, i * 30, i * 30 + 30, "hero") for i in range(10)]}
        self.assertTrue(warns(DR.check_storyboard_direction(long_sb, "long"), "a long film changes composition"))

    def test_legacy_storyboard_gets_a_note_not_a_warning(self):
        f = DR.check_storyboard_direction({"scenes": [scene(1, 0, 10), scene(2, 10, 20)]}, "short")
        self.assertEqual([m for lvl, m in f if lvl == "warn"], [])
        self.assertTrue(any("no scene carries `shot`" in m for _, m in f))


class TestStoryDirection(unittest.TestCase):
    def good_review(self):
        mechs = ["unexpected-fact", "contradiction", "surprising-demonstration"]
        return {"rulebook_version": "1.6.0", "personality": {"id": "curious-wit"},
                "hook": {"chosen_why": "the demonstration is the picture", "directions": [
                    {"mechanism": m, "line": "l", "visual_event": "v", "curiosity_gap": "g", "promise": "p", "personality_moment": "m", "chosen": i == 2}
                    for i, m in enumerate(mechs)]},
                "ending": {"takeaway": "t", "callback": "c", "end_card": {"brand": "Sinew"}}}

    def test_complete_record_passes(self):
        self.assertEqual(warns(DR.check_story_direction(self.good_review(), None, {"visual_hook": {"event": "e", "supports": "s"}}), ""), [])

    def test_three_rewordings_are_one_direction(self):
        r = self.good_review()
        for d in r["hook"]["directions"]:
            d["mechanism"] = "contradiction"
        self.assertTrue(warns(DR.check_story_direction(r, None, {"visual_hook": {}}), "share a mechanism"))

    def test_missing_pieces_are_named(self):
        f = DR.check_story_direction({"rulebook_version": "1.6.0", "hook": {}}, None, {})
        for needle in ("no `hook.directions`", "no visual hook", "no personality", "no `ending`"):
            self.assertTrue(warns(f, needle), needle)

    def test_old_rulebook_is_a_note(self):
        f = DR.check_story_direction({"rulebook_version": "1.5.0", "hook": {}}, None, {})
        self.assertEqual([m for lvl, m in f if lvl == "warn"], [])
        self.assertTrue(f)

    def test_humour_above_the_ceiling_is_flagged(self):
        brief = {"voice": {"personality": "storyteller-reverent", "humour": "cheeky"}}
        self.assertTrue(warns(DR.check_story_direction(self.good_review() | {"personality": {"id": "storyteller-reverent"}}, brief, {"visual_hook": {}}), "above the ceiling"))


class TestFrameSupplement(unittest.TestCase):
    def test_similar_adjacent_scenes_are_found(self):
        def img(seed):
            return [[((x * 7 + y * 13 + seed * (x % 3)) % 255) for x in range(40)] for y in range(24)]
        a, b, c = img(0), img(0), [[255 - v for v in row] for row in img(5)]
        h = {"s1": DR.dhash(a), "s2": DR.dhash(b), "s3": DR.dhash(c)}
        f = DR.frame_similarity(h, ["s1", "s2", "s3"])
        self.assertEqual(len(f), 1)
        self.assertIn("s1 and s2", f[0][1])


if __name__ == "__main__":
    unittest.main()
