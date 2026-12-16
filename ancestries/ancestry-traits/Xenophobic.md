---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Dwarf|Dwarf]]"
replaces: "the dwarf's normal languages"
status: draft
pi-review: 2026-11-08
cards:
  - id: dwarf-xenophobic
    name: "Xenophobic"
    tags: [ancestry-slot/dwarf-languages]
    effects:
      - on: Bonus Languages
        limit: query-intelligence-bonus-languages
        to: 0
      - on: Linguistics Ranks per Language
        type: base
        magnitude: 4
    decks:
      - id: languages
        name: "Languages"
        cards: [language-dwarven]
---

# Xenophobic

**Ancestry**: [[rangoric-srd/ancestries/Dwarf|Dwarf]]. **Replaces**: the dwarf's normal languages.

Isolationist dwarves despise non-dwarven humanoids. They speak only Dwarven and do not gain any bonus languages from possessing a high Intelligence score. In addition, they learn only one language per 4 ranks of [[rangoric-srd/skills/Linguistics|Linguistics]] they possess. However, their untrusting nature gives them a +1 bonus against mind-affecting effects, except for fear effects.
