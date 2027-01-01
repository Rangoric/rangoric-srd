---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 15, Two-Weapon Fighting."
status: draft
pi-review: 2026-11-06
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "Add your full Strength bonus to damage rolls made with your off-hand weapon."
cssclasses: [srd-card, srd-feat]
cards:
  - id: double-slice
    name: "Double Slice"
    tags: [combat-style/two-weapon, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-dexterity
        minimum: 15
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: two-weapon-fighting
        count: 1
        as-of: levels
    on: Off-Hand Full Strength # an off-hand attack adds all of the Strength bonus to damage (query-weapon-off-hand-half-strength)
    type: base
    magnitude: 1
---

# Double Slice

_Fighter bonus feat_

- **Prerequisites** Dex 15, [[rangoric-srd/feats/Two-Weapon Fighting|Two-Weapon Fighting]]

Your off-hand weapon while dual-wielding strikes with greater power.

**Benefit**: Add your full Strength bonus to damage rolls made with your off-hand weapon.

**Normal**: You add only half your Strength bonus to damage rolls made with a weapon in your off hand.
