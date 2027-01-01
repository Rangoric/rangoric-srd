---
srd-type: "weapon"
section: "Equipment"
table-name: "Dagger, punching"
proficiency: "simple"
category: "light"
cost-gp: 2
damage-small: "1d3"
damage-medium: "1d4"
critical: "x3"
weight-lb: 1
damage-type: "Piercing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: punching-dagger
    base: breaks-as-light-blade
    name: "Punching Dagger"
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
  - id: weapon-proficiency-punching-dagger
    name: "Weapon Proficiency (Punching Dagger)"
    short-name: "Punching Dagger"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: punching-dagger
---

# Punching Dagger

_Simple light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x3
- **Type** Piercing
- **Cost** 2 gp
- **Weight** 1 lb.

^stats

A punching dagger’s blade is attached to a horizontal handle that projects out from the fist when held.

This weapon uses the light blade row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
