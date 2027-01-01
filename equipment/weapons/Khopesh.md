---
srd-type: "weapon"
section: "Equipment"
table-name: "Khopesh"
proficiency: "exotic"
category: "one-handed"
cost-gp: 20
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
weight-lb: 8
damage-type: "Slashing"
special: ["trip"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: khopesh
    base: breaks-as-one-handed-blade
    name: "Khopesh"
    tags: [item, weapon, held, exotic, one-handed, melee, trip, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 80
    cost: 2000
    die-count: 1
    die-sides: 8
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-khopesh
    name: "Weapon Proficiency (Khopesh)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: khopesh
---

# Khopesh

_Exotic one-handed melee weapon (trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 20 gp
- **Weight** 8 lb.

^stats

This heavy blade has a convex curve near the end, making its overall shape similar to a [[rangoric-srd/equipment/weapons/Battleaxe|battleaxe]].

A khopesh is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-trip|trip]] weapon.
