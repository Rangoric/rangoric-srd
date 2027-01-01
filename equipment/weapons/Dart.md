---
srd-type: "weapon"
section: "Equipment"
table-name: "Dart"
proficiency: "simple"
category: "ranged"
cost-gp: 0.5
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
range-ft: 20
weight-lb: 0.5
damage-type: "Piercing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dart
    base: breaks-as-light-hafted
    name: "Dart"
    tags: [item, weapon, held, simple, ranged, thrown, weapon-group/thrown, two-weapon-light]
    settable-values: [size]
    weight: 5
    cost: 50
    die-count: 1
    die-sides: 4
    range: 20
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dart
    name: "Weapon Proficiency (Dart)"
    short-name: "Dart"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: dart
---

# Dart

_Simple ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 5 sp
- **Weight** 1/2 lb.

^stats

This thrown weapon is larger than an arrow and shorter than a javelin, with a weighted tip and a shorter range than a javelin. Most darts are wooden shafts with a thick metal point.

This weapon uses the light hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
