---
srd-type: "weapon"
section: "Equipment"
table-name: "Longbow, horse archer’s composite"
proficiency: "exotic"
category: "ranged"
cost-gp: 160
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
range-ft: 130
weight-lb: 3
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Arrows|Arrows]]"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/bows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: horse-archers-composite-longbow
    base: breaks-as-projectile-weapon
    name: "Horse Archer's Composite Longbow"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/bows]
    uses: 2
    settable-values: [size, strength-rating, cost]
    takes-ammunition: ammunition-kind/arrows
    counts-as: horse-archers-longbow
    strength-rating: 0
    weight: 30
    cost: 16000
    die-count: 1
    die-sides: 8
    multiplier: 3
    range: 130
    damage-types: [piercing]
    attack-query: query-weapon-composite-attack
    damage-query: query-weapon-composite-damage
---

# Horse Archer's Composite Longbow

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Range** 130 ft.
- **Cost** 160 gp
- **Weight** 3 lb.

^stats

The composite horse archer’s bows follow all of the normal rules for composite bows, including strength ratings. It otherwise conforms to the rules detailed for the horse archer’s longbow.
