---
srd-type: "weapon"
section: "Equipment"
table-name: "Gutblade"
proficiency: "simple"
category: "light"
cost-gp: 5
damage-small: "1d3"
damage-medium: "1d4"
critical: "18-20/x2"
weight-lb: 1
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades]
cards:
  - id: gutblade
    base: breaks-as-light-blade
    name: "Gutblade"
    tags: [item, weapon, held, simple, light-weapon, melee, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 10
    cost: 500
    die-count: 1
    die-sides: 4
    threat: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-gutblade
    name: "Weapon Proficiency (Gutblade)"
    short-name: "Gutblade"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: gutblade
---

# Gutblade

_Simple light melee weapon._ Cost 5 gp; Dmg 1d3 (S), 1d4 (M); Critical 18-20/x2; Weight 1 lb.; Type Piercing. ^stats

A tiny weapon, the gutblade is a single-edged dagger with an arrow shaped tip and a sharp backward sweeping hook on the front of the blade. Designed by barbarian tribes for skinning and gutting, this blade often sees use as a secondary weapon in battle.
