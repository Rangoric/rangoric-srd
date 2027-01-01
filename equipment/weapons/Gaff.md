---
srd-type: "weapon"
section: "Equipment"
table-name: "Gaff"
proficiency: "simple"
category: "light"
cost-gp: 2
damage-small: "1d4"
damage-medium: "1d4"
critical: "x3"
weight-lb: 1
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: gaff
    base: breaks-as-light-hafted
    name: "Gaff"
    tags: [item, weapon, held, simple, light-weapon, melee, weapon-group/close]
    settable-values: [size, uses]
    weight: 10
    cost: 200
    die-count: 1
    die-sides: 4
    multiplier: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-gaff
    name: "Weapon Proficiency (Gaff)"
    short-name: "Gaff"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: gaff
---

# Gaff

_Simple light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4
- **Critical** x3
- **Type** Piercing
- **Cost** 2 gp
- **Weight** 1 lb.

^stats

The gaff is little more than a 6 inch long barbed fishhook affixed in a perpendicular fashion to a wooden, bone or steel rod roughly four inches long and no more than an inch in circumference.

This weapon uses the light hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
