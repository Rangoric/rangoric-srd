---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 17, Point Blank Shot, Rapid Shot, base attack bonus +6"
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "As a standard action, you may fire two arrows at a single opponent within 30 feet. Both arrows use the same attack roll (with a –4 penalty) to determine success and deal damage normally (but see Special)."
cssclasses: [srd-card, srd-feat]
cards:
  - id: manyshot
    name: "Manyshot"
    tags: [combat-style-level/archery-6, combat-style/archery, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-dexterity
        minimum: 17
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: point-blank-shot
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: rapid-shot
        count: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 6
        as-of: levels
    decks:
      - id: actions
        name: "Actions"
        cards: [manyshot-two-arrows, manyshot-three-arrows, manyshot-four-arrows]
  - id: manyshot-two-arrows # one attack roll at -4; a hit deals its damage once per arrow, a critical only the first; a standard action of its own, never a full attack's first
    base: action-attack-steps
    action-type: standard
    name: "Manyshot: 2 Arrows"
    tags: [first-attack]
    effects:
      - on: Attack
        type: penalty
        magnitude: -4
        for: self
      - on: Damage Rolls # one more arrow than the bow's one
        type: untyped
        magnitude: 1
        for: self
      - on: Attack Barred # arrows: a bow only
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-not-bow
    do:
      - id: hit
        attack: equipped
        ranged-within: 30 # "a single opponent within 30 feet"
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        confirm-query: query-weapon-automatic-confirmation
        hands-query: query-weapon-hands
        nonlethal-query: query-weapon-nonlethal
        misfire-query: query-weapon-misfire
        damage-rolls-query: query-weapon-damage-rolls
  - id: manyshot-three-arrows # from base attack bonus +11; -6 in all
    base: manyshot-two-arrows
    name: "Manyshot: 3 Arrows"
    effects:
      - on: Attack
        type: penalty
        magnitude: -2
        for: self
      - on: Damage Rolls
        type: untyped
        magnitude: 1
        for: self
      - on: Attack Barred
        type: base
        magnitude: 1
        for: self
        conditional-when-query: query-manyshot-below-11
  - id: manyshot-four-arrows # from base attack bonus +16; -8 in all
    base: manyshot-three-arrows
    name: "Manyshot: 4 Arrows"
    effects:
      - on: Attack
        type: penalty
        magnitude: -2
        for: self
      - on: Damage Rolls
        type: untyped
        magnitude: 1
        for: self
      - on: Attack Barred
        type: base
        magnitude: 1
        for: self
        conditional-when-query: query-manyshot-below-16
  - id: query-weapon-damage-rolls
    name: "Damage Rolls"
    tags: [query]
    steps:
      - add-subject: damage-rolls
      - at-least: 1
      - add-value: Damage Rolls
        sum-of: [untyped]
  - id: query-weapon-not-bow # 0 for a bow, 1 for anything else
    name: "Not a Bow"
    tags: [query]
    steps:
      - count-subject-tags: weapon-group/bows
      - multiply: -1
      - add: 1
  - id: query-manyshot-below-11 # 1 while base attack bonus is below +11
    name: "Base Attack Bonus Below +11"
    tags: [query]
    steps:
      - add: 11
      - subtract-query: query-base-attack-bonus
      - at-least: 0
      - at-most: 1
  - id: query-manyshot-below-16 # 1 while base attack bonus is below +16
    name: "Base Attack Bonus Below +16"
    tags: [query]
    steps:
      - add: 16
      - subtract-query: query-base-attack-bonus
      - at-least: 0
      - at-most: 1
---

# Manyshot

_Fighter bonus feat_

- **Prerequisites** Dex 17, Point Blank Shot, Rapid Shot, base attack bonus +6

**Benefit**: As a standard action, you may fire two arrows at a single opponent within 30 feet. Both arrows use the same attack roll (with a –4 penalty) to determine success and deal damage normally (but see Special).

For every five points of base attack bonus you have above +6, you may add one additional arrow to this attack, to a maximum of four arrows at a base attack bonus of +16. However, each arrow after the second adds a cumulative –2 penalty on the attack roll (for a total penalty of –6 for three arrows and –8 for four).

Damage reduction and other resistances apply separately against each arrow fired.

**Special**: Regardless of the number of arrows you fire, you apply precision-based damage only once. If you score a critical hit, only the first arrow fired deals critical damage; all others deal regular damage.

A 6th-level ranger who has chosen the archery combat style is treated as having Manyshot even if he does not have the prerequisites for it, but only when he is wearing light or no armor.
