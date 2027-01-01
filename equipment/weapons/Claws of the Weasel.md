---
srd-type: "weapon"
section: "Equipment"
table-name: "Claws of the weasel"
proficiency: "simple"
category: "light"
cost-gp: 5
damage-small: "1d3"
damage-medium: "1d4"
critical: "x4"
weight-lb: 1
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: claws-of-the-weasel
    base: breaks-as-light-metal-hafted
    name: "Claws of the Weasel"
    tags: [item, weapon, worn-on-hand, simple, light-weapon, melee, weapon-group/close]
    settable-values: [size]
    weight: 10
    cost: 500
    die-count: 1
    die-sides: 4
    multiplier: 4
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    decks:
      - id: glove-hand
        name: "Hand"
        capacity:
          - tag: hand-full
            value: 1
  - id: weapon-proficiency-claws-of-the-weasel
    name: "Weapon Proficiency (Claws of the Weasel)"
    short-name: "Claws of the Weasel"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: claws-of-the-weasel
---

# Claws of the Weasel

_Simple light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x4
- **Type** Piercing
- **Cost** 5 gp
- **Weight** 1 lb.

^stats

These items fit like gauntlets, and have 6 inch metal claws that can be used for both climbing and for fighting. For combat purposes, they function the same as spiked gauntlets. When a character wears these when making a [[rangoric-srd/skills/Athletics|Athletics]] check, he receives a +4 circumstance bonus.
