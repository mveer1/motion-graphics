# Consolidated Media Review: Triceps Training Ranked (`triceps-training-ranked`)

- **Target:** `projects/fitness/series-gym-101/triceps-training-ranked` (`renders/landscape/final.mp4`, `1280x720`, `168.00s`, SHA-256 `c5d45e1cd72d...`)
- **Review Status:** `partial` | **Overall Verdict:** `fail_critical_issue` | **Recommendation:** `hold` | **Confidence:** `low`

## Domain Scorecard (Reported Separately)
| Domain | Score | Status | Review | Findings (CF) | Notes |
|---|---:|---|---|---:|---|
| Video | **34.2 / 100** | `fail_critical_issue` | `complete` (w=100) | 16 (4) | FAIL / REQUIRES FIX (34.2/100, 3.42/10). While the export is technically clean with cohesive Sinew colors, accurate s3 b... |
| Audio | **54.9 / 100** | `needs_substantial_work` | `partial` (w=35) | 10 (0) | Partial objective audio review (listening unavailable; applicable_weight=35/100, partial score 54.9/100, status needs_su... |
| Narration | **63.4 / 100** | `usable_with_revisions` | `complete` (w=100) | 11 (0) | Usable with revisions (63.4/100, high confidence, 0 critical failures). Triceps Training Ranked delivers a clear, concis... |

## Top Findings (P0–P1)
- **MC-001 (P0 · video · CF-001 / V1):** Rank #2 'Lying triceps extension' (skull crushers, badge 'BEHIND-HEAD ANGLE') renders K.stations exercise 'barbell-bench-press' over mid-chest with pectoral and anterior-deltoid highlights instead of elbow extension behind the head.
- **MC-002 (P0 · video · CF-002 / V1):** Rank #4 'Cable triceps pushdown' explicitly states 'Arms at your sides just cap the long-head stretch', but renders 'overhead-press' (seated dumbbell shoulder press, arms pressed overhead, zero cable apparatus).
- **MC-003 (P0 · video · CF-003 / V1):** Rank #6 'Dumbbell triceps kickback' (badge 'ZERO BOTTOM TENSION') continues displaying the 'push-up' animation from s7 with zero dumbbell, hinged torso, elbow kickback, or gravity dead-zone visual.
- **MC-004 (P0 · video · CF-004 / V11):** Across both s7 and s8 (31.68s, 18.9% of runtime), the push-up Tibi is positioned too far right so the head, neck, shoulders/arms, and right hand are cropped outside x=1280.
- **MC-005 (P1 · video · V-001 / V8):** brief.json selects Direction A ('One corridor, one camera (borderless)', Three.js 3D Tibi, continuous 3D camera glides, golden starburst finale) and explicitly avoids 'slide-like bordered boxes around text (MGL-012)'. The rendered video instead uses 2D Cobalt Sculpt Tibi, flat unshaded SVG gym geometry, 2px-bordered rounded cream cards with shadows and nested bordered boxes, and a 6-pill progress strip.
- **MC-006 (P1 · video · V-002 / V4):** One fixed wide two-column view persists for 152.08s. #camera only shifts scale 1.00-1.05 and y -5px/+3px over 15-21s scenes while #cards and #prog remain completely stationary outside #camera.
- **MC-007 (P1 · video · V-003 / V1):** s2 ('Three triceps heads') loops overhead-triceps-extension without showing or labeling the lateral, medial, or long heads, scapula attachment, or arms-down vs overhead stretch. s9 ('Three quick form upgrades', 133.675-152.075s) repeats the same overhead extension without locking-elbow guides, paired-exercise framing, or RIR cues.
- **MC-008 (P1 · video · V-004 / V2):** Badge '+28.5% LONG HEAD' covers Tibi's hand and dumbbell at 36.0s (s3_mid); 'BODYWEIGHT COMPOUND' covers Tibi's entire face/head at 74.6s (s5_mid); flame hair grazes/clips y=0 at 66.9s (s5_start); in s10 the blue Sinew icon overlaps row '#6 Dumbbell kickback' bottom border (158.35-167.6s) and ghosted dumbbell/leg poke outside ttr-board (152.42s).
- **MC-009 (P1 · video · V-005 / V6):** Identical card-left/character-right layout repeats across 9 consecutive scenes (90.5% of video). overhead-triceps-extension plays across s1-s3 and s9 (65.43s active = 38.9% of runtime; 48.4% including faded s10), and push-up repeats across s7-s8 (31.68s = 18.9%).
- **MC-010 (P1 · video · V-006 / V10):** In side-profile overhead extension (6.97s, 15.8s, 36.0s, 142.6s), a bright red/coral vertical oval muscle patch sits on the front edge of the head/raised upper arm resembling a mouth/mask across Tibi's face. In s6_mid (92.33s), overhead-press flares sharp blue wing-like triangles below both armpits with flat detached red deltoid caps. In s5_mid (74.6s), the right hand disappears behind the hip.
- **MC-011 (P1 · video · V-007 / V5):** All scene transitions s1-s9 repeat the same fade-up card replacement (0.26s out / 0.34s in) and 0.35s in-place character dissolve, ignoring storyboard wipe/push/pan cues. Progress pill '#6' stays highlighted red throughout s9 ('Three quick form upgrades').
- **MC-012 (P1 · video · V-008 / V3):** Cards remain visually unchanged for 14-19s after initial entry. s3 bars animate at ~26.1s instead of syncing to spoken trial figures (~33-38s). Start frames of s3-s8 show empty beige pip tracks for 0.45s (scaleX: 0). s9_start (134.03s) leaves ~65% of the card empty with slow 4.5s item staggers. metrics.json detects a 2.43s freeze (164.10-166.53s) during s10's 6px linear drift.

## Coverage Note
- Independent `video-critic`, `audio-critic`, and `narration-critic` reports are saved alongside this file in `qa/media-review/`.
- Perceptual audio listening (`final_mix_listened`) remains flagged `partial` because `read_file` returned generated transcripts rather than live monitor playback.
