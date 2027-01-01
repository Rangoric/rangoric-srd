---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You get a +1 bonus on attack and damage rolls with ranged weapons at ranges of up to 30 feet."
cssclasses: [srd-card, srd-feat]
cards:
  - id: point-blank-shot
    name: "Point Blank Shot"
    tags: [combat-style/archery, feat, fighter-bonus, magus-bonus, sorcerer-bonus/fey, sorcerer-bonus/stormborn, unique]
    effects:
      - on: Attack
        type: untyped
        magnitude: 1
        for-query: query-weapon-ranged-within-30
      - on: Damage
        type: untyped
        magnitude: 1
        for-query: query-weapon-ranged-within-30
---

# Point Blank Shot

_Fighter bonus feat_

**Benefit**: You get a +1 bonus on attack and damage rolls with ranged weapons at ranges of up to 30 feet.
