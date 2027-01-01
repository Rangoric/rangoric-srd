---
srd-type: "weapon"
section: "Equipment"
table-name: "Sica"
proficiency: "exotic"
category: "light"
cost-gp: 10
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 2
damage-type: "Slashing"
special: ["performance"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: sica
    base: breaks-as-light-blade
    name: "Sica"
    tags: [item, weapon, held, exotic, light-weapon, melee, performance-weapon, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 1000
    die-count: 1
    die-sides: 6
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-sica
    name: "Weapon Proficiency (Sica)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: sica
---

# Sica

_Exotic light melee weapon (performance)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Slashing
- **Cost** 10 gp
- **Weight** 2 lb.

^stats

This blade is a smaller, lighter version of the [[rangoric-srd/equipment/weapons/Shotel|shotel]]. You gain a +1 bonus on attack rolls with a sica against opponents using bucklers, light shields, or heavy shields.

A sica is a [[rangoric-srd/equipment/Performance (Quality)|performance weapon]].
