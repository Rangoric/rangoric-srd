---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 13, base attack bonus +1."
status: draft
pi-review: 2026-11-06
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You can choose to take a –1 penalty on all ranged attack rolls to gain a +2 bonus on all ranged damage rolls. When your base attack bonus reaches +4, and every 4 points after that, the penalty grows by 1 and the bonus by 2."
cssclasses: [srd-card, srd-feat]
cards:
  - id: deadly-aim
    name: "Deadly Aim"
    tags: [combat-style/crossbow, feat, fighter-bonus, magus-bonus, sorcerer-bonus/stormborn, unique]
    prerequisites:
      - query: query-dexterity
        minimum: 13
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
    decks:
      - id: actions
        name: "Actions"
        cards: [deadly-aim-form]
  - id: deadly-aim-form # a round's first attack made with Deadly Aim: the text fixes the number, so one form
    name: "Deadly Aim"
    tags: [attack-form]
    action-tags: first-attack
    effects:
      - on: Form Barred # a ranged attack only, asked with the kind the action makes it as
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-not-ranged
      - on: Deadly Aim
        type: base
        magnitude: 1
        for: self
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: deadly-aim-active
        maximum: 0
    recoil:
      - add-card: deadly-aim-active
        deck: buffs
  - id: deadly-aim-active # until the character's next turn
    name: "Deadly Aim (active)"
    tags: [buff, unique]
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: query-deadly-aim-number # the penalty on ranged attack rolls; 0 when not using Deadly Aim
    name: "Deadly Aim"
    tags: [query]
    steps:
      - add-value: Deadly Aim # the form's, on the attack it is chosen with
        best-of: [base]
      - count-cards-by-template: deadly-aim-active
      - at-most: 1
      - multiply-query: query-base-attack-bonus-steps
  - id: query-deadly-aim-damage # twice the number, on a ranged attack only
    name: "Deadly Aim"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-weapon-not-ranged
      - multiply-query: query-deadly-aim-number
      - multiply: 2
---

# Deadly Aim

_Fighter bonus feat_

- **Prerequisites** Dex 13, base attack bonus +1

You can make exceptionally deadly ranged attacks by pinpointing a foe's weak spot, at the expense of making the attack less likely to succeed.

**Benefit**: You can choose to take a –1 penalty on all ranged attack rolls to gain a +2 bonus on all ranged damage rolls. When your base attack bonus reaches +4, and every 4 points after that, the penalty grows by 1 and the bonus by 2. You must choose before making an attack roll, and the effects last until your next turn. The bonus doesn’t apply to touch attacks or effects that don’t deal hit point damage.
