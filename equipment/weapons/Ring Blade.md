---
srd-type: "weapon"
section: "Equipment"
table-name: "Ring blade"
proficiency: "exotic"
category: "one-handed"
cost-gp: 25
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 4
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades]
cards:
  - id: ring-blade
    base: breaks-as-one-handed-blade
    name: "Ring Blade"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 40
    cost: 2500
    die-count: 1
    die-sides: 6
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-ring-blade
    name: "Weapon Proficiency (Ring Blade)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: ring-blade
---

# Ring Blade

_Exotic one-handed melee weapon._ Cost 25 gp; Dmg 1d4 (S), 1d6 (M); Critical x2; Weight 4 lb.; Type Slashing. ^stats

This weapon consists of a circular blade with a crossbar running across its diameter. It can either be used as an exotic melee weapon or as a shield. Its wielder can switch between functions from round to round. If enchanted, its bonus applies offensively when used as a weapon, and defensively when used as a shield.
