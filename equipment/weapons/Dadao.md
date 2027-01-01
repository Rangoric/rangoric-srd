---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, dadao"
proficiency: "martial"
category: "one-handed"
cost-gp: 25
damage-small: "1d4"
damage-medium: "1d6"
critical: "19–20/x3"
weight-lb: 5
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dadao
    base: breaks-as-one-handed-blade
    name: "Dadao"
    tags: [item, weapon, held, martial, one-handed, melee, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 50
    cost: 2500
    die-count: 1
    die-sides: 6
    threat: 2
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dadao
    name: "Weapon Proficiency (Dadao)"
    short-name: "Dadao"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: dadao
---

# Dadao

_Martial one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 19–20/x3
- **Type** Slashing
- **Cost** 25 gp
- **Weight** 5 lb.

^stats

This heavy single-bladed sword bears a long handle and a curved, tapered blade. It can be wielded either one or two handed to deal powerful blows in melee.
