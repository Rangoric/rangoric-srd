---
srd-type: "weapon"
section: "Equipment"
table-name: "Blowgun"
proficiency: "simple"
category: "ranged"
cost-gp: 2
damage-small: "1"
damage-medium: "1d2"
critical: "x2"
range-ft: 20
weight-lb: 1
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Blowgun Darts|Blowgun Darts]]"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: blowgun
    base: breaks-as-projectile-weapon
    name: "Blowgun"
    tags: [item, weapon, held, simple, ranged, projectile, weapon-group/thrown]
    settable-values: [size]
    takes-ammunition: ammunition-kind/blowgun-darts
    weight: 10
    cost: 200
    die-count: 1
    die-sides: 2
    range: 20
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-no-strength-damage
  - id: weapon-proficiency-blowgun
    name: "Weapon Proficiency (Blowgun)"
    short-name: "Blowgun"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: blowgun
---

# Blowgun

_Simple ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d2 (Small 1)
- **Critical** x2
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 2 gp
- **Weight** 1 lb.

^stats

Blowguns are generally used to deliver debilitating (but rarely fatal) [[rangoric-srd/rules/Afflictions#Poison|poisons]] from a distance. They are nearly silent when fired.

While one dose of poison coats only a single arrow, the same amount of poison coats three needles or quills.
