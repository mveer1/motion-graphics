#!/usr/bin/env python3
"""Show 'CDN' in captions where the narration carries the IPA respelling for the voice. Re-run after every
`studio.py captions <slug> --timing words` (that command re-reads src/narration.json, which holds the respelling)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
BAD = "[CDN](/ˌsiːdiːˈɛn/)"
for rel in ("src/captions.js", "captions/how-cdns-make-internet-faster.vtt", "audio/words.json"):
    p = ROOT / rel
    s = p.read_text(encoding="utf-8")
    n = s.count(BAD)
    p.write_text(s.replace(BAD, "CDN"), encoding="utf-8", newline="\n")
    print(rel, n)
