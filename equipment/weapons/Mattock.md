---
srd-type: "weapon"
section: "Equipment"
table-name: "Mattock"
proficiency: "martial"
category: "two-handed"
cost-gp: 12
damage-small: "1d6"
damage-medium: "2d4"
critical: "x4"
weight-lb: 12
damage-type: "Piercing"
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/axes]
cards:
  - id: mattock
    base: breaks-as-two-handed-hafted
    name: "Mattock"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/axes]
    uses: 2
    settable-values: [size, uses]
    weight: 120
    cost: 1200
    die-count: 2
    die-sides: 4
    multiplier: 4
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-mattock
    name: "Weapon Proficiency (Mattock)"
    short-name: "Mattock"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: mattock
---

# Mattock

_Martial two-handed melee weapon._ Cost 12 gp; Dmg 1d6 (S), 2d4 (M); Critical x4; Weight 12 lb.; Type Piercing. ^stats

Derived from the digging tool of the same name, a mattock resembles a two-handed pick, but with a chisel-like blade instead of a point.

A mattock is [[rangoric-srd/equipment/Fragile (Quality)|fragile]].
