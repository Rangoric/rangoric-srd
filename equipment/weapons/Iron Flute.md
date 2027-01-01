---
srd-type: "weapon"
section: "Equipment"
table-name: "Flute, iron"
proficiency: "simple"
category: "one-handed"
cost-gp: 5
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: 1
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: iron-flute
    base: breaks-as-one-handed-metal-hafted
    name: "Iron Flute"
    tags: [item, weapon, held, simple, one-handed, melee, weapon-group/hammers]
    settable-values: [size, uses]
    weight: 10
    cost: 500
    die-count: 1
    die-sides: 4
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-iron-flute
    name: "Weapon Proficiency (Iron Flute)"
    short-name: "Iron Flute"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: iron-flute
---

# Iron Flute

_Simple one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 5 gp
- **Weight** 1 lb.

^stats

(_Tie Di_): Nothing more than a flute made entirely of iron, the iron flute is not an obvious weapon, but can be used as a light baton in combat.

This weapon uses the one-handed metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
