---
srd-type: "weapon"
section: "Equipment"
table-name: "Battlehammer, dwarven"
proficiency: "exotic"
category: "two-handed"
cost-gp: 40
damage-small: "1d8"
damage-medium: "1d10"
critical: "x3"
weight-lb: 20
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dwarven-battlehammer
    base: breaks-as-two-handed-hafted
    name: "Dwarven Battlehammer"
    tags: [item, weapon, held, exotic, two-handed, melee, weapon-familiarity/dwarven, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 200
    cost: 4000
    die-count: 1
    die-sides: 10
    multiplier: 3
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dwarven-battlehammer
    name: "Weapon Proficiency (Dwarven Battlehammer)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: dwarven-battlehammer
---

# Dwarven Battlehammer

_Exotic two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x3
- **Type** Bludgeoning
- **Cost** 40 gp
- **Weight** 20 lb.

^stats

A dwarven battlehammer is too large to use in one hand unless the wielder is Large size or greater.
