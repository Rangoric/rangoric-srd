---
srd-type: "weapon"
section: "Equipment"
table-name: "Broadsword, nine-ring"
aliases:
  - "Broadsword, Nine-Ring"
proficiency: "martial"
category: "one-handed"
cost-gp: 15
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 4
damage-type: "Slashing"
special: ["monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/heavy-blades, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: nine-ring-broadsword
    base: breaks-as-one-handed-blade
    name: "Nine-Ring Broadsword"
    tags: [item, weapon, held, martial, one-handed, melee, monk, weapon-group/heavy-blades, weapon-group/monk]
    settable-values: [size, uses]
    weight: 40
    cost: 1500
    die-count: 1
    die-sides: 8
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-nine-ring-broadsword
    name: "Weapon Proficiency (Nine-Ring Broadsword)"
    short-name: "Nine-Ring Broadsword"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: nine-ring-broadsword
---

# Nine-Ring Broadsword

_Martial one-handed melee weapon (monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Slashing
- **Cost** 15 gp
- **Weight** 4 lb.

^stats

This broad-bladed weapon has nine heavy rings threaded through its spine, providing additional weight to add to the force of its impressive chopping power.

A nine-ring broadsword is a special [[rangoric-srd/classes/Monk|monk]] weapon.
