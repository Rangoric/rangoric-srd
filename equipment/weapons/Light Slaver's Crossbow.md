---
srd-type: "weapon"
section: "Equipment"
table-name: "Crossbow, light slaver's"
proficiency: "exotic"
category: "ranged"
cost-gp: 250
damage-small: "1d3"
damage-medium: "1d4"
critical: "19–20/x2"
range-ft: 40
weight-lb: 6
damage-type: "Bludgeoning"
ammunition: ["[[rangoric-srd/equipment/weapons/Bolas Bolts|Bolas Bolts]]"]
status: draft
pi-review: 2026-11-16
tags: [item, weapon-group/crossbows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: light-slavers-crossbow
    base: breaks-as-projectile-weapon
    name: "Light Slaver's Crossbow"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/crossbows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/bolas-bolts
    weight: 60
    cost: 25000
    die-count: 1
    die-sides: 4
    threat: 2
    range: 40
    damage-types: [bludgeoning]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-no-strength-damage
  - id: weapon-proficiency-light-slavers-crossbow
    name: "Weapon Proficiency (Light Slaver's Crossbow)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: light-slavers-crossbow
---

# Light Slaver's Crossbow

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** 19–20/x2
- **Type** Bludgeoning
- **Range** 40 ft.
- **Cost** 250 gp
- **Weight** 6 lb.

^stats

This crossbow shoots ammunition called [[rangoric-srd/equipment/weapons/Bolas Bolts|bolas bolts]] instead of [[rangoric-srd/equipment/weapons/Crossbow Bolts|crossbow bolts]]. It comes in both light and heavy varieties (but not double, hand, or repeating crossbow varieties) with the same reload action as a conventional crossbow of its type.
