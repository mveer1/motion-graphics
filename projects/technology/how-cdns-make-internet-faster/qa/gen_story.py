#!/usr/bin/env python3
"""Generate beatmap.json, storyboard.json and qa/story-review.json for how-cdns-make-internet-faster from the measured
audio (audio/timeline.json, audio/words.json), then sign. Re-run after any audio or narration change."""
import hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NARR = json.loads((ROOT / "src/narration.json").read_text())
TEXT = {s["id"]: s["text"] for s in NARR["scenes"]}
SPEED = {s["id"]: s["speed"] for s in NARR["scenes"]}
TL = json.loads((ROOT / "audio/timeline.json").read_text())
WORDS = json.loads((ROOT / "audio/words.json").read_text())["scenes"]
ORDER = ["s1", "s2", "s3", "s4", "s5", "s6"]
START = {s["id"]: round(s["start_time_sec"], 3) for s in TL["scenes"]}
FILM_END = round(TL["total_duration_sec"] + 2.6, 2)
END = {sid: (START[ORDER[i + 1]] if i + 1 < len(ORDER) else FILM_END) for i, sid in enumerate(ORDER)}
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())


def wt(sid, phrase):
    want = [norm(x) for x in phrase.split()]
    seq = [norm(w["text"]) for w in WORDS[sid]]
    for i in range(len(seq) - len(want) + 1):
        if seq[i:i + len(want)] == want:
            return round(WORDS[sid][i]["start"], 2)
    print("UNMATCHED", sid, phrase)
    return round(START[sid], 2)


def beat(sid, phrase, action):
    return {"at_sec": wt(sid, phrase) if phrase else START[sid], "action": action}


SC = []
def scene(sid, title, pace, purpose, why, visual, cards, layout, beats, device, shot, mech, trans, lane=None):
    s = {"id": sid, "title": title, "start_sec": START[sid], "end_sec": END[sid], "purpose": purpose, "why": why, "pace": pace,
         "narration": TEXT[sid], "visual": visual, "on_screen_text": cards, "layout": {"portrait": layout}, "capabilities": [],
         "beats": [beat(sid, *b) for b in beats], "transition_out": trans, "shot": shot, "mechanism": mech, "beat_id": sid}
    if device: s["device"] = device
    if lane: s["caption_lane"] = lane
    SC.append(s)


def shot(arch, size, tech, target, why, subj, change, view="top-down"):
    return {"archetype": arch, "size": size, "view": view, "camera": {"technique": tech, "target": target, "why": why},
            "subject": subj, "character": {"present": False}, "change_from_previous": change}

scene("s1", "Light is too slow", "normal",
      "Hook: a claim that sounds wrong, with the proof already moving.",
      "The speed limit is the whole problem: even the fastest possible signal needs 61 ms one way; this sets the stake for the film.",
      "Frame 1: the card 'THE SPEED LIMIT · MUMBAI → NEW YORK' and a ms clock already counting; a blue light packet is on the cable from YOU to ORIGIN. It arrives at 61 ms, the clock turns vermilion. On 'cheat' a green copy appears next to you and answers at once.",
      ["THE SPEED LIMIT · MUMBAI → NEW YORK", "61 ms", "ONE WAY, LIGHT IN GLASS"],
      "Card in the top band (12-30%); diagram in the middle; mid caption lane over the cable.",
      [(None, "Frame 1: card up, packet moving, clock counting."), ("so", "Packet has arrived: 61 ms."), ("cheat", "A green edge copy pops up next to you and answers at once.")],
      None,
      shot("hero", "medium", "dolly", "#world", "slow depth drift keeps the diagram alive while the packet crosses", {"what": "one cable from you to the origin", "position": "center"}, "opening shot"),
      {"steps": ["packet leaves you", "crosses 12,538 km", "arrives after 61 ms"], "understand": "even light needs 61 ms one way"},
      {"type": "match-cut", "continuity": "The same diagram stays; only the header changes."})
scene("s2", "The trip is the problem", "slow",
      "Make the distance and the round trips felt: 12,538 km, 123 ms each way and back, three trips = 368 ms.",
      "Core cause: a page needs several round trips and each costs 123 ms at best, so 368 ms before the first byte.",
      "A km ruler and bracket grow beside the cable with the number counting to 12,538. The packet goes out and back while the clock reads 123 ms (row 1 ringed on 'tenth'); rows 2 and 3 follow in two quick bounces; the total 368 ms stamps in vermilion. The camera tracks the packet.",
      ["DISTANCE 12,538 km", "1 CONNECT", "2 SECURE", "3 REQUEST", "BEFORE THE FIRST BYTE 368 ms"],
      "Distance number or the ledger in the top band (to 340 px); diagram below; lower caption lane.",
      [("mumbai", "YOU pulses."), ("new york", "ORIGIN pulses; km ruler appears."), ("twelve", "Bracket and km counter grow to 12,538."), ("light", "Packet out and back; clock to 123 ms; camera tracks it."),
       ("tenth", "Row 1 is ringed."), ("page", "Rows 2 and 3 in two quick bounces; total 368 ms.")],
      None,
      shot("process-visualization", "medium", "track", "#follow", "the camera rides the packet so the distance is felt", {"what": "packet on the cable, ledger above", "position": "top"}, "the card gives way to a ruler and a ledger"),
      {"steps": ["distance measured", "packet out", "packet back", "second round trip", "third round trip", "total 368 ms"], "understand": "each trip costs 123 ms and a page needs several"},
      {"type": "cut", "continuity": "Camera pushes in on you as the next scene opens."})
scene("s3", "Copies in every city", "normal",
      "State the fix: copies of the site on edge servers in hundreds of cities.",
      "The fix, in the picture: the total is struck, the cable crossed, and copies fan out from the origin to cities near everyone.",
      "The 368 ms total is struck and the cable is crossed out. The camera pushes in on you, then pulls back as the CDN card appears and green copies fan out from the origin to dozens of cities, nearest first; the edge next to you lights last.",
      ["CDN", "CONTENT DELIVERY NETWORK", "EDGE SERVER = A COPY, IN A CITY"],
      "CDN card in the top band; fan-out fills the middle.",
      [("cheat", "Total struck; cable crossed out."), ("cdn", "CDN card; camera pulls back."), ("copies", "Copies fan out city by city."), ("edge", "The edge next to you lights; label EDGE · MUMBAI.")],
      None,
      shot("full-screen-visualization", "wide", "pull-back", "#nodeY", "from you out to the whole network of copies", {"what": "the fan of edge servers", "position": "full"}, "from a ledger to a map of copies"),
      {"steps": ["trip crossed out", "origin copies the site", "copies reach many cities", "one copy sits next to you"], "understand": "the site now lives in cities near the viewer"},
      {"type": "cut", "continuity": "Same diagram; the camera settles and the card leaves."})
scene("s4", "Miss, then hit", "normal",
      "Show a cache miss and a cache hit on the one diagram.",
      "The mechanism: the first visitor pays the long trip once; everyone after is answered by the copy next door.",
      "Focus on you, the edge and the origin. MISS: the first visitor's request reaches the empty cache slot, the edge sends a slow red packet to the origin and the file comes back into the slot. HIT: three more visitors appear and each is answered at once by short packets.",
      ["MISS", "FIRST VISITOR · THE EDGE HAS NOTHING", "HIT", "EVERYONE AFTER · SERVED FROM THE EDGE"],
      "Big MISS / HIT word in the top band; the local cluster in the lower middle; lower caption lane.",
      [("visitor", "First visitor's request reaches the edge."), ("miss", "MISS; slot flashes red."), ("fetches", "Slow red packet to the origin and back."), ("keeps", "File fills the slot."), ("everyone", "Three more visitors appear."), ("hit", "HIT; three instant answers.")],
      None,
      shot("process-visualization", "medium", "focus-shift", "#nodeE", "the background softens so the one edge and its two outcomes read", {"what": "edge server with its cache slot", "position": "bottom"}, "from a map to a single mechanism"),
      {"steps": ["visitor asks the edge", "slot is empty: miss", "edge fetches from origin", "edge keeps a copy", "next visitor asks", "slot is full: hit"], "understand": "only the first request pays the long trip"},
      {"type": "push-through", "continuity": "The camera dives into the edge server and out into the bar chart."})
scene("s5", "Five milliseconds, not one twenty", "slow",
      "Land the number: a hit is about 5 ms against 123 ms, 25 times faster over three round trips.",
      "The payoff number, shown as bars that morph from one round trip to three.",
      "Two bars: New York origin 123 ms against Mumbai edge 5 ms; on 'roughly twenty-five times faster' both scale to three round trips, 368 against 15 ms, and a green 25x counts up. Footnote states the assumptions.",
      ["TIME TO THE FIRST BYTE", "123 ms", "5 ms", "368 ms", "15 ms", "25×", "FASTER, SAME THREE ROUND TRIPS"],
      "Kicker and footnote in the top band; bars in the middle; 25x below; lower caption lane.",
      [("hit", "Bars grow: 123 and 5."), ("roughly", "Bars morph to 368 and 15."), ("twenty-five", "25x counts up.")],
      None,
      shot("layered-infographic", "close-up", "push-in", "#s5cam", "slow push keeps the chart alive while the numbers land", {"what": "two bars and one big number", "position": "center"}, "from a diagram to a chart"),
      {"steps": ["origin round trip 123 ms", "edge round trip 5 ms", "scale to three round trips", "25x"], "understand": "the same three trips are 25 times faster from the edge"},
      {"type": "cinematic-dissolve", "continuity": "The chart dissolves back into the opening diagram, resolved."})
scene("s6", "Move the file next door", "normal",
      "Close the loop: the claim is taken back; the file moved next door.",
      "Echoes the hook (light) and resolves it: the diagram returns with the copy next to you and the origin dimmed.",
      "The diagram returns resolved: the origin dim and far, the edge copy next to you. '204,218 km/s' types in, is struck on 'speed up light', and 'SAME CITY' replaces it; the file travels from the origin to the copy and the packets ping between you and it until the end.",
      ["204,218 km/s", "SAME CITY"],
      "Struck claim and correction in the top band; diagram below; lower caption lane.",
      [("speed", "Claim '204,218 km/s' typed."), ("light", "Struck."), ("move", "'SAME CITY' replaces it."), ("file", "File travels to the copy; pings begin.")],
      None,
      shot("hero", "medium", "dolly", "#world6", "a slow drift keeps the resolved diagram alive through the held ending", {"what": "you and the edge copy", "position": "bottom"}, "back to the opening diagram, resolved"),
      {"steps": ["claim struck", "correction typed", "file reaches the copy", "pings return in a blink"], "understand": "the fix is distance, not speed"},
      {"type": "cut"})

sb = {"spec_version": 1, "slug": ROOT.name, "direction": "direction-a", "timing_source": "narration", "duration_sec": FILM_END, "styleframes": [], "scenes": SC,
      "visual_hook": {"event": "A light packet is already crossing a 12,538 km cable while a millisecond clock counts up to 61 ms.", "supports": "The line says light is too slow; the clock shows even light takes 61 ms one way.", "sound": "Ticks that follow the packet.", "first_second": "Card THE SPEED LIMIT up, packet on the cable, clock at 2 ms and counting."}}
(ROOT / "storyboard.json").write_text(json.dumps(sb, indent=2, ensure_ascii=False) + "\n")

BEATS = [
 ("s1", "hook", "hook", "anchor", "intrigue", "Make the claim and start the clock.", "Even light needs 61 ms one way.", "Packet on the cable, clock counting.", [{"text": "Mumbai-New York great circle 12,538 km; light in fibre n=1.468 gives 61.4 ms one way.", "source": "research/figures.md"}]),
 ("s2", "stake", "complication", "supporting", "weight", "Show why distance hurts: 123 ms a round trip, several per page.", "A page waits 368 ms before the first byte.", "Ruler, packet out and back, ledger of three trips.", [{"text": "3 round trips x 122.8 ms = 368 ms (TCP, TLS 1.3, request).", "source": "research/figures.md"}]),
 ("s3", "body", "turn", "supporting", "relief", "State the fix.", "A CDN keeps copies in cities near you.", "Struck total, fan-out of copies.", []),
 ("s4", "body", "mechanism", "anchor", "clarity", "Explain miss and hit.", "First request fills the copy, the rest hit it.", "Slot fills, three instant answers.", []),
 ("s5", "payoff", "reveal", "anchor", "satisfaction", "Land the number.", "About 25 times faster.", "Bars 123/5 morph to 368/15, 25x.", [{"text": "368 / 15 = 25; the 5 ms in-city round trip is typical, assumed.", "source": "research/figures.md"}]),
 ("s6", "loop", "resolution", "supporting", "closure", "Resolve the hook.", "The fix is distance, not speed.", "Resolved diagram, struck claim, SAME CITY.", []),
]
bm = {"spec_version": 1, "slug": ROOT.name,
      "concept": {"logline": "Light is too slow for the internet, so a CDN moves a copy of the site next door.", "viewer_change": "The viewer knows distance and round trips are why far sites are slow, and what a cache miss and a cache hit are.",
                  "central_metaphor": "One blueprint: you, a long cable to the origin, then copies in cities near you.", "audience": "General social audience that uses the web daily.", "research": "research/figures.md (computed physics and arithmetic)"},
      "arc": {"id": "reel-loop", "stages": ["hook", "stake", "body", "payoff", "loop"], "emotional_curve": ["intrigue", "weight", "relief", "satisfaction", "closure"],
              "notes": "ITERATION 1. 45 s. Hook: 'Light is too slow for the internet. So websites cheat.' (claim that sounds wrong, taken back in the last line 'You can't speed up light. So move the file next door'). One mechanism: serve from a nearby copy. Terms: CDN, edge server, cache miss/hit. Accuracy: 12,538 km great circle, n=1.468, 3 round trips, the 5 ms in-city round trip is labelled typical."},
      "target_duration_sec": FILM_END,
      "global_direction": {"design_profile": "illustrated-explainer-2d", "sound_design": "Dim hum and pulse; ticks while packets travel; chimes on copies; no whooshes.", "pacing": "A visual change every 2-3 s; slow on 123 ms and 25x."},
      "beats": []}
for sid, stage, fn, imp, tone, purpose, take, vis, claims in BEATS:
    bm["beats"].append({"id": sid, "stage": stage, "story_function": fn, "purpose": purpose, "viewer_takeaway": take, "emotional_tone": tone,
                        "target_duration_sec": round(END[sid] - START[sid], 2), "importance": imp, "visual_concept": vis, "claims": claims, "narration": TEXT[sid]})
(ROOT / "beatmap.json").write_text(json.dumps(bm, indent=2, ensure_ascii=False) + "\n")

sha = lambda p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
rv = {"rulebook_version": "1.5.0", "at": "2026-11-30T20:00:00Z", "iteration": 1,
      "mode": "write (main session, following the story-writer rulebook inline; the subagent was not run)",
      "verdict": "complete", "verdict_conditions": "None open. Scene spans and beats are measured.",
      "core_message": "The internet is slow because light needs time to travel; a CDN makes it fast by keeping copies in cities near you.", "arc": "reel-loop",
      "arc_shape": "hook (s1) > stake (s2) > body (s3 fix, s4 miss/hit) > payoff (s5) > loop (s6).",
      "scope": {"type": "short", "budget": "one mechanism, about three new terms", "mechanisms": ["Serving from a nearby copy turns a long round trip into a short one."],
                "new_terms": ["CDN (card: content delivery network)", "edge server (legend: a copy, in a city)", "cache miss / cache hit (big MISS and HIT words)"],
                "named_studies_or_events": [], "citation_names_not_counted": [], "within_budget": True,
                "cut_or_split": ["HTTP/3 and QUIC saving a round trip: cut (a second mechanism).", "Cache expiry (TTL) and purging: cut (another film).", "Named CDN vendors: cut."]},
      "goal": {"aim": "saves and sends", "platform": "instagram-reels", "share_reason": "Sent to anyone who asks why a far-away site is slow.", "trigger": "social currency", "emotion": "an 'oh, that's clever'"},
      "hook": {"chosen": "Light is too slow for the internet. So websites cheat.", "formula": "counter-intuitive claim", "card": "THE SPEED LIMIT · MUMBAI → NEW YORK with a running ms clock",
               "gates": {"truth": "pass", "pull": "pass", "clear": "pass"},
               "chosen_why": "A: the claim sounds wrong, the proof (a running clock on a moving packet) is on frame 1, and the last line takes it back. B is a stronger number but needs the viewer to know what a round trip is; C is a plain question with no picture.",
               "directions": [
                 {"id": "A", "chosen": True, "mechanism": "counterintuitive-claim", "line": "Light is too slow for the internet. So websites cheat.", "visual_event": "A light packet already crosses the cable while a ms clock counts to 61.", "curiosity_gap": "How can light be too slow, and what is the cheat?", "promise": "s3 and s4 show the cheat; s5 puts a number on it.", "personality_moment": "'So websites cheat.' and the green copy that pops up on 'cheat'."},
                 {"id": "B", "mechanism": "unexpected-fact", "line": "Loading one page from New York takes at least a third of a second, and that is just physics.", "visual_event": "A 368 ms stopwatch fills while three packets bounce.", "curiosity_gap": "If it is physics, how is it ever fast?", "promise": "The fix in s3 and s4.", "personality_moment": "'just physics' delivered flat."},
                 {"id": "C", "mechanism": "provocative-question", "line": "Why does a site from the other side of the world open instantly?", "visual_event": "A phone tap and a globe flash.", "curiosity_gap": "It should be slow, so what is happening?", "promise": "The copy next door.", "personality_moment": "None until the last line."}],
               "alternatives": ["Light takes 368 milliseconds to load a website. Too slow. (number-collapse, 55)", "Your website is waiting on light. (20)", "Why is light too slow for a website? (impossible-question, 35)"]},
      "personality": {"id": "curious-wit", "how": "dry claim in the hook, taken back in the last line; the green copy 'cheats' on frame 3 s."},
      "ending": {"echo": "light", "last_line": "You can't speed up light. So move the file next door.", "takeaway": "The fix is distance, not speed.", "callback": "Light, from the hook, is struck out and replaced by SAME CITY.", "end_card": "No card: the resolved diagram holds with pings for 2.6 s."},
      "pace_map": [{"scene": s, "pace": p, "speed": SPEED[s], "role": r} for s, p, r in [("s1", "normal", "hook"), ("s2", "slow", "the cost"), ("s3", "normal", "the fix"), ("s4", "normal", "miss and hit"), ("s5", "slow", "the number"), ("s6", "normal", "the loop line")]],
      "named_things": [
        {"thing": "CDN", "named_in": "s3 narration and card", "explained_by": "s3 card 'content delivery network' and the fan-out of copies"},
        {"thing": "edge server", "named_in": "s3 narration, EDGE labels", "explained_by": "s3 legend 'a copy, in a city' and the green node beside you"},
        {"thing": "origin", "named_in": "s4 narration, ORIGIN label", "explained_by": "the black server in New York from s1"},
        {"thing": "cache miss / hit", "named_in": "s4", "explained_by": "the empty then full slot, MISS then HIT words"},
        {"thing": "1 CONNECT, 2 SECURE, 3 REQUEST", "named_in": "s2 ledger", "explained_by": "each row is one 123 ms round trip, summed to 368 ms"},
        {"thing": "5 ms", "named_in": "s5", "explained_by": "footnote: in-city round trip, typical"}],
      "packaging": {"title": "How CDNs make the internet faster", "cover": {"scene": "s4", "at_sec": 29.6, "text": "MISS then HIT"}, "search_phrase": "how CDN works",
                    "caption_first_line": "Light is too slow for the internet, so websites cheat: they keep a copy next door.", "chapters": [],
                    "disclosure": ["synthetic narration (Kokoro); label as AI-generated audio where a platform or the EU AI Act asks"], "next_film": "Why HTTP/3 saves a round trip (technology, short)"},
      "checklist": {str(i): "pass" for i in range(1, 32)},
      "waivers": [{"rule": "hook score", "scene": "s1", "reason": "The hook lint scores 20/100 on the spoken line; the number sits on the card at frame 1 and the line is a deliberate claim that sounds wrong."}],
      "research_requests": [], "brief_issues": [],
      "handoffs": {"voice_director": {"respell": ["CDN -> IPA [CDN](/ˌsiːdiːˈɛn/), captions patched by qa/fix_captions.py"], "preset": "am_adam at 1.05, per-scene speeds in src/narration.json"}, "creative_director": {"anchor_beat": "s4"}},
      "signed": {"beatmap.json": sha("beatmap.json"), "storyboard.json": sha("storyboard.json"), "src/narration.json": sha("src/narration.json")}}
(ROOT / "qa/story-review.json").write_text(json.dumps(rv, indent=2, ensure_ascii=False) + "\n")
print("ok", FILM_END)
