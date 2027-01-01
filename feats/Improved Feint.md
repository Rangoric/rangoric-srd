---
srd-type: "feat"
section: "Feats"
prerequisites: "Int 13, Combat Expertise."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You can make a Deception check to feint in combat as a move action."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-feint
    name: "Improved Feint"
    tags: [combat-style/deceptive, feat, fighter-bonus, magus-bonus, monk-bonus, monk-bonus-level/6, sorcerer-bonus/dreamspun, unique]
    prerequisites: # a mesmerist's Consummate Liar stands in for both
      - query: query-improved-feint-intelligence
        minimum: 13
        as-of: levels
      - query: query-either-card-by-id
        query-params:
          first: combat-expertise
          second: mesmerist-consummate-liar
        minimum: 1
        as-of: levels
    decks:
      - id: actions
        name: "Actions"
        cards: [action-feint-move]
  - id: action-feint-move
    base: action-feint
    name: "Feint (Move Action)"
    action-type: move
  - id: query-improved-feint-intelligence # the Intelligence score, or at least 13 with Consummate Liar
    name: "Intelligence for Improved Feint"
    tags: [query]
    steps:
      - count-cards-by-template: mesmerist-consummate-liar
      - at-most: 1
      - multiply: 13
      - add-query: query-intelligence
---

# Improved Feint

_Fighter bonus feat_

- **Prerequisites** Int 13, Combat Expertise

**Benefit**: You can make a Deception check to feint in combat as a move action.

**Normal**: Feinting takes the action the [[rangoric-srd/combat/Combat Special Attacks#Feint|feint]] rule gives.
