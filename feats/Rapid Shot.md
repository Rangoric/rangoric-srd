---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 13, Point Blank Shot."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You can get one extra attack per round with a ranged weapon. The attack is at your highest base attack bonus, but each attack you make in that round (the extra one and the normal ones) takes a –2 penalty."
cssclasses: [srd-card, srd-feat]
cards:
  - id: rapid-shot
    name: "Rapid Shot"
    tags: [combat-style/archery, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-dexterity
        minimum: 13
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: point-blank-shot
        count: 1
        as-of: levels
    decks:
      - id: actions
        name: "Actions"
        cards: [rapid-shot-form, rapid-shot-extra-attack]
  - id: rapid-shot-form # an attack made rapid shooting: the full action, any weapon, -2 on every attack of the round
    name: "Use Rapid Shot"
    tags: [attack-form]
    action-type: full
    action-tags: starts-full-attack
    effects:
      - on: Attack
        type: penalty
        magnitude: -2
        for: self
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: rapid-shot-active
        maximum: 0
    recoil:
      - add-card: rapid-shot-active # its state: every later attack of the round takes the -2
        deck: buffs
  - id: rapid-shot-extra-attack # the one extra attack with a ranged weapon, at the highest base attack bonus; listed only after Use Rapid Shot
    base: action-attack-steps
    name: "Rapid Shot: Extra Attack"
    tags: [full-attack]
    action-type: full
    effects:
      - on: Attack Barred # a ranged attack only
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-not-ranged
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: rapid-shot-active
        count: 1
  - id: rapid-shot-active # until the shooter's next round: -2 on every attack
    name: "Rapid Shot (active)"
    tags: [buff, unique]
    effects:
      - on: Attack
        type: penalty
        magnitude: -2
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: query-weapon-not-ranged # 0 for a ranged attack, 1 for anything else
    name: "Not Ranged"
    tags: [query]
    steps:
      - count-subject-tags: ranged
      - multiply: -1
      - add: 1
---

# Rapid Shot

_Fighter bonus feat_

- **Prerequisites** Dex 13, Point Blank Shot

**Benefit**: You can get one extra attack per round with a ranged weapon. The attack is at your highest base attack bonus, but each attack you make in that round (the extra one and the normal ones) takes a –2 penalty. You must use the full attack action to use this feat.

A 2nd-level ranger who has chosen the archery combat style is treated as having Rapid Shot, even if he does not have the prerequisites for it, but only when he is wearing light or no armor.
