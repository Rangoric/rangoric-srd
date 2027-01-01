---
srd-type: "feat"
section: "Feats"
prerequisites: "Goblin."
status: draft
pi-review: 2026-11-24
tags: [fighter-bonus, ancestry-feat]
kind: "Fighter bonus, ancestry feat"
summary: "You can wield Medium firearms without taking the penalty for an inappropriately sized weapon."
cssclasses: [srd-card, srd-feat]
cards:
  - id: goblin-gunslinger
    name: "Goblin Gunslinger"
    tags: [feat, fighter-bonus, ancestry-feat, magus-bonus, unique]
    prerequisites:
      - query: query-ancestry-goblin
        count: 1
        as-of: levels
    on: Inappropriately Sized Weapon
    type: size-reduction
    magnitude: 8 # all of it: a Medium firearm is at most 4 steps from any wielder (-8)
    for-tags: [weapon-group/firearms]
    for-query: query-weapon-made-for-medium
  - id: query-weapon-made-for-medium
    name: "Made for Medium"
    tags: [query]
    steps:
      - add-subject: size # steps from Medium
      - multiply-subject: size # squared: 0 for Medium, 1 or more otherwise
      - at-most: 1
      - multiply: -1
      - add: 1
---

# Goblin Gunslinger

_Fighter bonus, ancestry feat_

- **Prerequisites** [[rangoric-srd/ancestries/Goblin|Goblin]]

You have learned how to fire the big guns.

**Benefit**: You can wield Medium [[rangoric-srd/equipment/Firearms|firearms]] without taking the penalty for an inappropriately sized weapon.

**Normal**: You take the [[rangoric-srd/equipment/Firearms|penalty for an inappropriately sized firearm]].
