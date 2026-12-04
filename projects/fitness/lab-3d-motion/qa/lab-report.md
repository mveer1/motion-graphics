# Lab report: 3D Tibi motion test (2026-11-12)

Purpose: replace the 2D rig's popping curl, press and raise, add free camera angles, and learn what the skill files and tools were missing. Not a film: no narration, no story sign-off.

- Composition: `src/index.html` (three clips: standing curl 0-6.2 s, dumbbell press 6.2-12.6 s, lateral raise 12.6-18.8 s; orbiting camera; labels tracked from 3D muscle anchors).
- Render: `renders/lab3d.mp4` (gitignored). Contact sheet: `qa/contact-sheet.png`.
- Numbers, defects found and open items: `.claude/skills/fitness/references/motion-3d.md`, section "Lab results".
- Regenerate: `python3.12 scripts/studio.py sync lab-3d-motion`, then `python3 scripts/session-guard.py run --slug lab-3d-motion --cwd projects/lab-3d-motion/src render -- hyperframes render . --fps 30 --quality looks --low-memory-mode --output ../renders/lab3d.mp4 < /dev/null`.
