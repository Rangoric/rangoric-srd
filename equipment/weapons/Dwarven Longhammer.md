---
srd-type: "weapon"
section: "Equipment"
table-name: "Longhammer, dwarven"
aliases:
  - "Longhammer, Dwarven"
proficiency: "exotic"
category: "two-handed"
cost-gp: 70
damage-small: "1d10"
damage-medium: "2d6"
critical: "x3"
weight-lb: 20
damage-type: "Bludgeoning"
special: ["reach"]
status: draft
pi-review: 2026-11-22
tags: [item, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dwarven-longhammer
    base: breaks-as-two-handed-hafted
    name: "Dwarven Longhammer"
    tags: [item, weapon, held, exotic, two-handed, melee, reach, weapon-familiarity/dwarven, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 200
    cost: 7000
    die-count: 2
    die-sides: 6
    multiplier: 3
    reach: 10
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dwarven-longhammer
    name: "Weapon Proficiency (Dwarven Longhammer)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: dwarven-longhammer
---

# Dwarven Longhammer

_Exotic two-handed melee weapon (reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d6 (Small 1d10)
- **Critical** x3
- **Type** Bludgeoning
- **Cost** 70 gp
- **Weight** 20 lb.

^stats

These heavy-headed bludgeons are often carved or cast with monstrous faces or drilled with tiny holes to create a menacing whistling as they are swung through the air.
