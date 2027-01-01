---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You make attack rolls with simple weapons normally."
cssclasses: [srd-card, srd-feat]
cards:
  - id: simple-weapon-proficiency
    name: "All Simple Weapons"
    tags: [proficiency]
    on: Proficient
    type: base
    magnitude: 1
    for-tags: [simple]
  - id: simple-weapon-proficiency-feat
    name: "Simple Weapon Proficiency"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-for-good-by-id
        query-params:
          id: simple-weapon-proficiency
        maximum: 0
        as-of: levels
        choosing-only: true
    decks:
      - id: proficiency
        cards: [simple-weapon-proficiency]
---

# Simple Weapon Proficiency

_Fighter bonus feat_

**Benefit**: You make attack rolls with simple weapons normally.

**Normal**: When using a weapon with which you are not proficient, you take a –4 penalty on attack rolls.

**Special**: Characters of most classes are automatically proficient with all simple weapons, so they need not select this feat; each class says which weapons it is proficient with.
