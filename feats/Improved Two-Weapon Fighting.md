---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 17, Two-Weapon Fighting, base attack bonus +6."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "In addition to the standard single extra attack you get with an off-hand weapon, you get a second attack with it, albeit at a –5 penalty."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-two-weapon-fighting
    name: "Improved Two-Weapon Fighting"
    tags: [combat-style-level/two-weapon-6, combat-style/two-weapon, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-dexterity
        minimum: 17
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: two-weapon-fighting
        count: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 6
        as-of: levels
    decks:
      - id: actions
        name: "Actions"
        cards: [improved-two-weapon-fighting-attack]
  - id: improved-two-weapon-fighting-attack # the second attack with the off-hand weapon, five lower than the first
    base: action-off-hand-attack-steps
    name: "Two-Weapon Fighting: Second Off-Hand Attack"
    effects:
      - on: Attack
        type: penalty
        magnitude: -5
        for: self
---

# Improved Two-Weapon Fighting

_Fighter bonus feat_

- **Prerequisites** Dex 17, Two-Weapon Fighting, base attack bonus +6

**Benefit**: In addition to the standard single extra attack you get with an off-hand weapon, you get a second attack with it, albeit at a –5 penalty.

**Normal**: Without this feat, you can only get a single extra attack with an off-hand weapon.

A 6th-level ranger who has chosen the two-weapon combat style is treated as having Improved Two-Weapon Fighting, even if he does not have the prerequisites for it, but only when he is wearing light or no armor.
