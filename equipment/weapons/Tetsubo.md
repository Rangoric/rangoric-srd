---
srd-type: "weapon"
section: "Equipment"
table-name: "Tetsubo"
proficiency: "exotic"
category: "two-handed"
cost-gp: 20
damage-small: "1d8"
damage-medium: "1d10"
critical: "x4"
weight-lb: 10
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/hammers, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: tetsubo
    base: breaks-as-two-handed-hafted
    name: "Tetsubo"
    tags: [item, weapon, held, exotic, two-handed, melee, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 2000
    die-count: 1
    die-sides: 10
    multiplier: 4
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-tetsubo
    name: "Weapon Proficiency (Tetsubo)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: tetsubo
---

# Tetsubo

_Exotic two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x4
- **Type** Bludgeoning
- **Cost** 20 gp
- **Weight** 10 lb.

^stats

A slight improvement over the [[rangoric-srd/equipment/weapons/Greatclub|greatclub]], this weapon consists of a long, slender length whose upper half is shod with a thick sheet of studded iron. The iron gives added weight and strength to the club, while the studs are designed to crack helmets and armor.
