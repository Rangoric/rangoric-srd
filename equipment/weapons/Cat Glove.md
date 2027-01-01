---
srd-type: "weapon"
section: "Equipment"
table-name: "Glove, cat"
proficiency: "exotic"
category: "light"
cost-gp: 5
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: 2
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: cat-glove
    base: breaks-as-leather-weapon
    name: "Cat Glove"
    tags: [item, weapon, worn-on-hand, exotic, light-weapon, melee, finesse, weapon-group/close]
    settable-values: [size]
    weight: 20
    cost: 500
    die-count: 1
    die-sides: 4
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Attack Barred # both hands are full: its claws are on the fingers that grip
        type: base
        magnitude: 1
        for: self
        conditional-when-query: query-hands-full
        conditional-minimum: 2
    decks:
      - id: glove-hand
        name: "Hand"
        capacity:
          - tag: hand-full
            value: 1
  - id: glove-hand-full # in a worn cat glove's Hand deck while its hand is the one that holds something: which hand that is, the wearer says
    name: "Glove Hand Full"
    tags: [hand-full]
    on: Attack Barred
    type: base
    magnitude: 1
    for: self
    conditional-when-query: query-hands-full
  - id: query-cat-gloves-free # cat gloves worn on a hand that holds nothing
    name: "Cat Gloves Free to Attack"
    tags: [query]
    steps:
      - count-cards-by-template: glove-hand-full
      - multiply: -1
      - add-query: query-hands-full
      - at-least: 0
      - count-cards-by-template: cat-glove
      - at-most: 2
      - subtract-query: query-hands-full
      - at-least: 0
  - id: weapon-proficiency-cat-glove
    name: "Weapon Proficiency (Cat Glove)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: cat-glove
---

# Cat Glove

_Exotic light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Slashing
- **Cost** 5 gp
- **Weight** 2 lb.

^stats

Cat gloves are tough yet supple leather gloves, each finger tipped with a small but sharp steel claw. These weapons are used to rake an opponent with a clawing action. Their surreptitious nature makes them a favorite weapon of many assassins and rogues. Opponents cannot disarm the wearer of a cat glove. An attack with a cat glove is considered an armed attack. The cost and weight given is for a single glove. The Weapon Finesse feat may be used to apply Dexterity modifiers instead of Strength modifiers to attack rolls.
