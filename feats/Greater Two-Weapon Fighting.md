---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 19, Improved Two-Weapon Fighting, Two-Weapon Fighting, base attack bonus +11."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You get a third attack with your off-hand weapon, albeit at a –10 penalty."
cssclasses: [srd-card, srd-feat]
cards:
  - id: greater-two-weapon-fighting
    name: "Greater Two-Weapon Fighting"
    tags: [combat-style-level/two-weapon-10, combat-style/two-weapon, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-dexterity
        minimum: 19
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: improved-two-weapon-fighting
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: two-weapon-fighting
        count: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 11
        as-of: levels
    decks:
      - id: actions
        name: "Actions"
        cards: [greater-two-weapon-fighting-attack]
  - id: greater-two-weapon-fighting-attack # the third attack with the off-hand weapon, ten lower than the first
    base: action-off-hand-attack-steps
    name: "Two-Weapon Fighting: Third Off-Hand Attack"
    effects:
      - on: Attack
        type: penalty
        magnitude: -10
        for: self
---

# Greater Two-Weapon Fighting

_Fighter bonus feat_

- **Prerequisites** Dex 19, Improved Two-Weapon Fighting, Two-Weapon Fighting, base attack bonus +11

**Benefit**: You get a third attack with your off-hand weapon, albeit at a –10 penalty.

An 11th-level ranger who has chosen the two-weapon combat style is treated as having Greater Two-Weapon Fighting, even if he does not have the prerequisites for it, but only when he is wearing light or no armor.
