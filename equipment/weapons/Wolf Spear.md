---
srd-type: "weapon"
section: "Equipment"
table-name: "Spear, wolf"
proficiency: "martial"
category: "two-handed"
cost-gp: 20
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 20
damage-type: "Piercing"
special: ["reach"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/spears]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: wolf-spear
    base: breaks-as-two-handed-hafted
    name: "Wolf Spear"
    tags: [item, weapon, held, martial, two-handed, melee, reach, weapon-group/spears]
    uses: 2
    settable-values: [size, uses]
    weight: 200
    cost: 2000
    die-count: 1
    die-sides: 8
    multiplier: 3
    reach: 10
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-wolf-spear
    name: "Weapon Proficiency (Wolf Spear)"
    short-name: "Wolf Spear"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: wolf-spear
---

# Wolf Spear

_Martial two-handed melee weapon (reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Cost** 20 gp
- **Weight** 20 lb.

^stats

(_Lan Qiang_): An exceedingly rare weapon, the wolf spear is a polearm of up to 15 feet in length. The spear’s head is surrounded by barbed, metal, treelike branches. A wolf spear is a Reach weapon. It can be used to strike opponents up to 10 feet away, but cannot be used against an adjacent foe.
