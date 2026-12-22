---
srd-type: "weapon"
section: "Equipment"
table-name: "Blade, rooster"
proficiency: "exotic"
category: "one-handed"
cost-gp: 16
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
weight-lb: 2
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/heavy-blades]
cards:
  - id: rooster-blade
    base: breaks-as-one-handed-blade
    name: "Rooster Blade"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 1600
    die-count: 1
    die-sides: 6
    multiplier: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-rooster-blade
    name: "Weapon Proficiency (Rooster Blade)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: rooster-blade
---

# Rooster Blade

_Exotic one-handed melee weapon._ Cost 16 gp; Dmg 1d4 (S), 1d6 (M); Critical x3; Weight 2 lb.; Type Piercing. ^stats

(Xiong Dao) Resembling a flattened all-metal tonfa with elaborate protrusions and a spear-like thrusting head, the rooster blade is used to stab. Rooster blades are normally used in pairs.
