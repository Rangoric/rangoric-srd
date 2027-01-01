---
srd-type: "feat"
section: "Feats"
prerequisites: "Str 13, base attack bonus +1."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "When you make an attack or a full attack with a melee weapon, you can take a penalty on melee attack rolls and combat maneuver checks and gain twice that number as a bonus on melee damage rolls."
cssclasses: [srd-card, srd-feat]
cards:
  - id: power-attack
    name: "Power Attack"
    tags: [bloodrager-bonus/abyssal, bloodrager-bonus/arcane, bloodrager-bonus/draconic, bloodrager-bonus/elemental, combat-style/two-handed-weapon, feat, fighter-bonus, magus-bonus, sorcerer-bonus/abyssal, sorcerer-bonus/boreal, sorcerer-bonus/djinni, sorcerer-bonus/draconic, sorcerer-bonus/efreeti, sorcerer-bonus/elemental, sorcerer-bonus/ghoul, sorcerer-bonus/marid, sorcerer-bonus/shaitan, unique]
    prerequisites:
      - query: query-strength
        minimum: 13
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
    on: Power Attack With Light Weapon # an unarmed strike is light and still adds the damage (query-weapon-power-attack-adds)
    type: base
    magnitude: 1
    for: unarmed-strike
    decks:
      - id: actions
        name: "Actions"
        cards: [power-attack-form-1, power-attack-form-2, power-attack-form-3, power-attack-form-4, power-attack-form-5, power-attack-form-6]
  - id: power-attack-form # an attack made with Power Attack at a chosen number: one form for each number, on a round's first attack
    name: "Power Attack"
    tags: [attack-form, abstract]
    action-tags: first-attack
    on: Form Barred # a melee attack only, asked with the kind the action makes it as
    type: base
    magnitude: 1
    for: self
    for-query: query-weapon-not-melee
  - id: power-attack-form-1
    base: power-attack-form
    name: "Power Attack (-1)"
    effects:
      - on: Power Attack
        type: base
        magnitude: 1
        for: self
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: power-attack-active
        maximum: 0
    recoil:
      - add-card: power-attack-active
        deck: buffs
        scalars:
          number: 1
  - id: power-attack-form-2
    base: power-attack-form
    name: "Power Attack (-2)"
    effects:
      - on: Power Attack
        type: base
        magnitude: 2
        for: self
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: power-attack-active
        maximum: 0
      - query: query-base-attack-bonus-steps # base attack bonus +4
        minimum: 2
    recoil:
      - add-card: power-attack-active
        deck: buffs
        scalars:
          number: 2
  - id: power-attack-form-3
    base: power-attack-form
    name: "Power Attack (-3)"
    effects:
      - on: Power Attack
        type: base
        magnitude: 3
        for: self
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: power-attack-active
        maximum: 0
      - query: query-base-attack-bonus-steps # base attack bonus +8
        minimum: 3
    recoil:
      - add-card: power-attack-active
        deck: buffs
        scalars:
          number: 3
  - id: power-attack-form-4
    base: power-attack-form
    name: "Power Attack (-4)"
    effects:
      - on: Power Attack
        type: base
        magnitude: 4
        for: self
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: power-attack-active
        maximum: 0
      - query: query-base-attack-bonus-steps # base attack bonus +12
        minimum: 4
    recoil:
      - add-card: power-attack-active
        deck: buffs
        scalars:
          number: 4
  - id: power-attack-form-5
    base: power-attack-form
    name: "Power Attack (-5)"
    effects:
      - on: Power Attack
        type: base
        magnitude: 5
        for: self
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: power-attack-active
        maximum: 0
      - query: query-base-attack-bonus-steps # base attack bonus +16
        minimum: 5
    recoil:
      - add-card: power-attack-active
        deck: buffs
        scalars:
          number: 5
  - id: power-attack-form-6
    base: power-attack-form
    name: "Power Attack (-6)"
    effects:
      - on: Power Attack
        type: base
        magnitude: 6
        for: self
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: power-attack-active
        maximum: 0
      - query: query-base-attack-bonus-steps # base attack bonus +20
        minimum: 6
    recoil:
      - add-card: power-attack-active
        deck: buffs
        scalars:
          number: 6
  - id: power-attack-active # until the character's next turn, at the number chosen
    name: "Power Attack (active)"
    tags: [buff, unique]
    scalars:
      - id: number
        start: 1
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: query-power-attack-active-cards
    name: "Power Attack (active)"
    tags: [query]
    find:
      - cards-by-template: power-attack-active
  - id: query-power-attack-active-number
    name: "Power Attack Number (active)"
    tags: [query]
    within: query-power-attack-active-cards
    steps:
      - add-scalar: number
  - id: query-power-attack-number # the number chosen: the penalty on melee attack rolls and combat maneuver checks; 0 when not using Power Attack
    name: "Power Attack"
    tags: [query]
    steps:
      - add-value: Power Attack # the form's, on the attack it is chosen with
        best-of: [base]
      - add-query: query-power-attack-active-number
  - id: query-power-attack-damage # twice the number, three times with a weapon wielded two-handed, nothing with a light one
    name: "Power Attack"
    tags: [query]
    steps:
      - add-query: query-weapon-power-attack-adds
      - multiply: 2
      - add-query: query-weapon-wielded-two-handed
      - multiply-query: query-power-attack-number
  - id: query-weapon-power-attack-adds # 1 for a melee attack that adds the damage: not a light weapon, nor a double weapon's other end, unless it is unarmed or natural
    name: "Power Attack Adds Damage"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-weapon-light
      - subtract-query: query-weapon-off-hand-double
      - add-value: Power Attack With Light Weapon # the feat's, for an unarmed strike
        best-of: [base]
      - add-query: query-weapon-natural
      - at-least: 0
      - at-most: 1
      - count-subject-tags: melee
      - subtract: 1
      - at-least: 0
---

# Power Attack

_Fighter bonus feat_

- **Prerequisites** Str 13, base attack bonus +1

**Benefit**: When you make an attack or a full attack with a melee weapon, you can take a penalty on melee attack rolls and combat maneuver checks and gain twice that number as a bonus on melee damage rolls. The most you can choose is 1, plus 1 more for every 4 points of base attack bonus (2 at +4, 3 at +8, and so on). You choose the number when you declare the attack, and the effects last until your next turn.

**Special**: With a two-handed weapon, or a one-handed weapon wielded in two hands, the damage bonus is three times the number instead. You can’t add the bonus from Power Attack to the damage dealt with a light weapon (except with unarmed strikes or natural weapon attacks), even though the penalty on attack rolls still applies. (Normally, you treat a double weapon as a one-handed weapon and a light weapon. If you choose to use a double weapon like a two-handed weapon, attacking with only one end of it in a round, you treat it as a two-handed weapon.)
