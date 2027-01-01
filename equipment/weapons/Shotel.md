---
srd-type: "weapon"
section: "Equipment"
table-name: "Shotel"
proficiency: "exotic"
category: "one-handed"
cost-gp: 30
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 3
damage-type: "Piercing"
special: ["performance"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: shotel
    base: breaks-as-one-handed-blade
    name: "Shotel"
    tags: [item, weapon, held, exotic, one-handed, melee, performance-weapon, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 30
    cost: 3000
    die-count: 1
    die-sides: 8
    multiplier: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-shotel
    name: "Weapon Proficiency (Shotel)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: shotel
---

# Shotel

_Exotic one-handed melee weapon (performance)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Cost** 30 gp
- **Weight** 3 lb.

^stats

The shotel is a downward-curving sword designed to reach over or around an opponent's shield. You gain a +1 bonus on attack rolls with a shotel against opponents using bucklers, light shields, or heavy shields.

A shotel is a [[rangoric-srd/equipment/Performance (Quality)|performance weapon]].
