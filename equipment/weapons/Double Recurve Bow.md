---
srd-type: "weapon"
section: "Equipment"
table-name: "Bow, double recurve"
proficiency: "martial"
category: "ranged"
cost-gp: 120
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
range-ft: 100
weight-lb: 3
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Arrows|Arrows]]"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/bows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-recurve-bow
    base: breaks-as-projectile-weapon
    name: "Double Recurve Bow"
    tags: [item, weapon, held, martial, ranged, projectile, weapon-group/bows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/arrows
    weight: 30
    cost: 12000
    die-count: 1
    die-sides: 8
    multiplier: 3
    range: 100
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-bow-damage
  - id: weapon-proficiency-double-recurve-bow
    name: "Weapon Proficiency (Double Recurve Bow)"
    short-name: "Double Recurve Bow"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: double-recurve-bow
---

# Double Recurve Bow

_Martial ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Range** 100 ft.
- **Cost** 120 gp
- **Weight** 3 lb.

^stats

The double recurve bow must be wielded with two hands. It is an incredibly powerful bow and should be considered the equivalent of a masterwork mighty _composite longbow +2_.
