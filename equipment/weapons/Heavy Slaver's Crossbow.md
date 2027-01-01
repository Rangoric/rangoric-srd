---
srd-type: "weapon"
section: "Equipment"
table-name: "Crossbow, heavy slaver's"
proficiency: "exotic"
category: "ranged"
cost-gp: 400
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
range-ft: 80
weight-lb: 12
damage-type: "Bludgeoning"
ammunition: ["[[rangoric-srd/equipment/weapons/Bolas Bolts|Bolas Bolts]]"]
status: draft
pi-review: 2026-11-16
tags: [item, weapon-group/crossbows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: heavy-slavers-crossbow
    base: breaks-as-projectile-weapon
    name: "Heavy Slaver's Crossbow"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/crossbows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/bolas-bolts
    weight: 120
    cost: 40000
    die-count: 1
    die-sides: 8
    threat: 2
    range: 80
    damage-types: [bludgeoning]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-no-strength-damage
  - id: weapon-proficiency-heavy-slavers-crossbow
    name: "Weapon Proficiency (Heavy Slaver's Crossbow)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: heavy-slavers-crossbow
---

# Heavy Slaver's Crossbow

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x2
- **Type** Bludgeoning
- **Range** 80 ft.
- **Cost** 400 gp
- **Weight** 12 lb.

^stats

This crossbow shoots ammunition called [[rangoric-srd/equipment/weapons/Bolas Bolts|bolas bolts]] instead of [[rangoric-srd/equipment/weapons/Crossbow Bolts|crossbow bolts]]. It comes in both light and heavy varieties (but not double, hand, or repeating crossbow varieties) with the same reload action as a conventional crossbow of its type.
