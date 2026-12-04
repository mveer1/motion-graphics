# Mythic Iconography & Storyteller Gate Audit — `brahma-begins-creation`

Reviewed against `.claude/skills/mythic-tales/SKILL.md`, `references/traditions/indian.md`, `references/quality-rubric.md`, and `projects/mythology/brahma-begins-creation/research.json`.

---

## Gate 1 — Storyteller Stance & Sources
- **Opening frame & attribution:** Scene 1 attributes the **Bhagavata Purana** in the very first spoken sentence (`0.27s`) and displays `"As told in / Bhagavata & Vishnu Puranas"` inside an illuminated cartouche (`0.14s`). Scene 2 explicitly names **Vishnu Purana (Book I, Ch. 2)**. Scene 8 attributes `"The Puranic reading turns creation into a mirror..."`.
- **Voice stance:** Pure `storyteller-reverent` (`am_onyx`, `cinematic` and `warm` presets). Never mocks sacred figures, never preaches devotional imperatives, never debunks myth as "fiction."
- **Copyright discipline:** *Mahagatha* (`docs/sources/mahagatha/mahagatha.json`, Tale #1) was used strictly as an index/finding aid. Every line of narration, claim, and structure derives verbatim from primary Puranas (*Bhagavata Purana* 3.8–10 & 2.9.6; *Vishnu Purana* Book I Ch. 2, Wilson 1840).

## Gate 2 — Deity Iconography & Dignity Checklist (Hindu American Foundation Sensitivities)
1. **Garbhodakasayi Vishnu / Narayana (`narayana-shesha`, Scene 4):**
   - **Skin colour:** Cloud-dark *shyama-blue* (`#3D5F82`) — not confused with Shiva or non-Hindu tropes.
   - **Garment & Crown:** Saffron-gold silk *pitambara* (`#E2A329`), tall tiered gilded *kirita makuta*, *Urdhva Pundra* mark, *Kaustubha* ruby necklace, *yajnopavita*.
   - **Four Identifiable Emblems:** *Panchajanya Shankha* (conch, back-right), blazing *Sudarshana Chakra* (discus, back-left), *Kaumodaki Gada* (mace, lower-right), and emergent umbilical *Padma* (navel lotus, `SB 3.8`).
   - **Bed:** Coiled five-hooded cosmic serpent *Ananta Shesha* over indigo cosmic waters.
2. **Brahma / Chaturmukha (`brahma-chaturmukha`, Scenes 4, 5, 6, 7):**
   - **Faces:** Four-faced (*Chaturmukha*, 3 faces visible frontally + tall central *jata-makuta* crown + silver sage beard matching historical iconography in Orchha mural & Kalighat scroll).
   - **Four Emblems:** *Akshamala* rosary (upper-right), *Kamandalu* water pot (upper-left), bound palm-leaf *Vedas* (`pustaka`, lower-right), blooming lotus (`padma`, lower-left), seated in serene *padmasana* over pink lotus petals & *Hamsa* (swan) pedestal medallion.
3. **Sacred Treatment Invariant:**
   - Sacred figures kept high and whole across `s4–s7` (never positioned at foot level under scrolling captions or chrome).
   - Zero bounce, squash, shatter, glitch, screen shake, or whoosh cues applied to deities.

## Gate 3 — Public-Domain & Museum Plate Verification & Credits
| Asset File | Title & Date | Institution & Rights | Visually Inspected | Credited in Film |
|---|---|---|---|---|
| `hiranyagarbha_the_golden_cosmic_egg_commons_69671721.jpg` | *Hiranyagarbha* by Manaku, ca. 1740 | Wikimedia Commons · Public Domain | Yes (`contact-portrait.png` @25.87s, full color) | `s3` credit badge + `s8` plaque |
| `brahma_shiva_cma_2007_155.jpg` | *Brahma-Shiva* (Chola Brahma), South India c. 975 | Cleveland Museum of Art (`2007.155`) · CC0 | Yes (`f06-t051.70.png`, full sculptural fidelity) | `s5` plate label + `s8` plaque |
| `vishnu_reclining_on_shesha_as_brahma_is_born_on__commons_71634924.jpg` | Reclining Vishnu on Shesha (Orchha, early 17th c.) | Wikimedia Commons · Public Domain | Yes (`f09-t077.57.png`, crisp detail) | `s7` plate label + `s8` plaque |
| `brahma_cma_2003_148.jpg` | *Brahma* (Kalighat painting, c. 1890) | Cleveland Museum of Art (`2003.148`) · CC0 | Yes (`f09-t077.57.png`, vibrant palette) | `s7` plate label + `s8` plaque |

## Gate 4 — Acoustic & Motion Craft Check
- Continuous oil lamp (`M.flicker`) illuminates rag paper (`#F4EFE6`) and Pattachitra border (`M.border`).
- Acoustic bed (`audio/bed.wav`) uses pure instrumental tanpura + deep ocean water shimmer (no mantra/chant).
- Pre-render `frame-review.py` reported `0` errors (`PASS`), zero tween conflicts (`motion-qa.py`), and `>11:1` contrast in deep cosmic `s6`.
