---
srd-type: "weapon"
section: "Equipment"
table-name: "Rope Dart"
proficiency: "exotic"
category: "ranged"
cost-gp: 1
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
range-ft: 20
damage-type: "Piercing"
special: ["blocking", "distracting", "monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/monk, weapon-group/thrown, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: rope-dart
    base: breaks-as-rope-weapon
    name: "Rope Dart"
    tags: [item, weapon, held, exotic, ranged, thrown, returns-to-hand, blocking, distracting, monk, weapon-group/monk, weapon-group/thrown] # the wielder retrieves it with a tug of the rope
    settable-values: [size]
    cost: 100
    die-count: 1
    die-sides: 4
    range: 20
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-rope-dart
    name: "Weapon Proficiency (Rope Dart)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: rope-dart
---

# Rope Dart

_Exotic ranged weapon (blocking, distracting, monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 1 gp
- **Weight** —

^stats

This deceptively complex weapon appears as nothing more than a 12-foot rope with a 6-inch-long, conical metal spike. Similar to a [[rangoric-srd/equipment/weapons/Meteor Hammer|meteor hammer]], it can be whirled at great speeds, then aimed to strike and pierce opponents with great reach. Once it strikes, the wielder can quickly retrieve the weapon with a tug of the rope.

A rope dart is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-blocking|blocking]] weapon. A rope dart is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-distracting|distracting]] weapon. A rope dart is a special [[rangoric-srd/classes/Monk|monk]] weapon.
