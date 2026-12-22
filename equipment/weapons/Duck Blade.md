---
srd-type: "weapon"
section: "Equipment"
table-name: "Blade, duck"
proficiency: "exotic"
category: "one-handed"
cost-gp: 12
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
weight-lb: 2
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/heavy-blades]
cards:
  - id: duck-blade
    base: breaks-as-one-handed-blade
    name: "Duck Blade"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 1200
    die-count: 1
    die-sides: 6
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-duck-blade
    name: "Weapon Proficiency (Duck Blade)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: duck-blade
---

# Duck Blade

_Exotic one-handed melee weapon._ Cost 12 gp; Dmg 1d4 (S), 1d6 (M); Critical x3; Weight 2 lb.; Type Slashing. ^stats

(Yuen Yang Yue) Also sometimes called a “Deer Horn,” the duck blade is formed from two interlocking crescent blades and is normally used in pairs.
