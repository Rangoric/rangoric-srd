---
srd-type: "weapon"
section: "Equipment"
table-name: "Underwater Light Crossbow"
proficiency: "simple"
category: "ranged"
cost-gp: 70
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
range-ft: 80
weight-lb: 4
damage-type: "Piercing"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/crossbows]
cards:
  - id: underwater-light-crossbow
    name: "Underwater Light Crossbow"
    tags: [item, weapon, held, simple, ranged, projectile, weapon-group/crossbows]
    uses: 2
    weight: 40
    cost: 7000
    die-count: 1
    die-sides: 8
    threat: 2
    range: 80
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-no-strength-damage
  - id: weapon-proficiency-underwater-light-crossbow
    name: "Weapon Proficiency (Underwater Light Crossbow)"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: underwater-light-crossbow
---

# Underwater Light Crossbow

_Simple ranged weapon._ Cost 70 gp; Dmg 1d6 (S), 1d8 (M); Critical 19–20/x2; Range Increment 80 ft.; Weight 4 lb.; Type Piercing. ^stats

An underwater light crossbow functions like its normal counterpart above water (the [[rangoric-srd/equipment/weapons/Light Crossbow|light crossbow]]), and can be used underwater. When fired underwater, the crossbow has a range increment of 20 feet. Anyone proficient with a normal [[rangoric-srd/equipment/weapons/Light Crossbow|light crossbow]] can use an underwater light crossbow.
