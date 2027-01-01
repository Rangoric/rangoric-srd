---
srd-type: "weapon"
section: "Equipment"
table-name: "Kestros"
proficiency: "exotic"
category: "ranged"
cost-gp: 1
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
range-ft: 50
weight-lb: 1
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Kestros Dart|Kestros Dart]]"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: kestros
    base: breaks-as-projectile-weapon
    name: "Kestros"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-familiarity/halfling, weapon-group/thrown]
    settable-values: [size]
    takes-ammunition: ammunition-kind/kestros-darts
    weight: 10
    cost: 100
    die-count: 1
    die-sides: 8
    multiplier: 3
    range: 50
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-kestros
    name: "Weapon Proficiency (Kestros)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: kestros
---

# Kestros

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Range** 50 ft.
- **Cost** 1 gp
- **Weight** 1 lb.

^stats

The kestros is an oddly shaped sling used for launching [[rangoric-srd/equipment/weapons/Kestros Dart|darts]]. Your Strength modifier applies on damage rolls when you use a kestros, just as it does for thrown weapons. You can fire—but not load—a kestros with one hand. Loading a kestros is a move action that requires two hands and provokes attacks of opportunity. [[rangoric-srd/ancestries/Halfling|Halflings]] treat the kestros as a martial weapon.
