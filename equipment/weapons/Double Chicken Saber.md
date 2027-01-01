---
srd-type: "weapon"
section: "Equipment"
table-name: "Double Chicken Saber"
proficiency: "martial"
category: "one-handed"
cost-gp: 12
damage-small: "1d4"
damage-medium: "1d6"
critical: "19–20/x2"
weight-lb: 3
damage-type: "Slashing"
special: ["disarm", "monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/heavy-blades, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-chicken-saber
    base: breaks-as-one-handed-blade
    name: "Double Chicken Saber"
    tags: [item, weapon, held, martial, one-handed, melee, disarm, monk, weapon-group/heavy-blades, weapon-group/monk]
    settable-values: [size, uses]
    weight: 30
    cost: 1200
    die-count: 1
    die-sides: 6
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-double-chicken-saber
    name: "Weapon Proficiency (Double Chicken Saber)"
    short-name: "Double Chicken Saber"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: double-chicken-saber
---

# Double Chicken Saber

_Martial one-handed melee weapon (disarm, monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 12 gp
- **Weight** 3 lb.

^stats

The tip of this 3-foot-long, straight-bladed sword is bent into two staggered, opposing sharpened spurs that can be used to pull weapons from an opponent's hands.

A double chicken saber is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-disarm|disarm]] weapon. A double chicken saber is a special [[rangoric-srd/classes/Monk|monk]] weapon.
