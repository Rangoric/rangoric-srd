---
srd-type: "weapon"
section: "Equipment"
table-name: "Bayonet"
proficiency: "simple"
category: "two-handed"
cost-gp: 5
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 1
damage-type: "Piercing"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/close, weapon-group/light-blades]
cards:
  - id: bayonet
    base: breaks-as-two-handed-blade
    name: "Bayonet"
    tags: [item, weapon, held, simple, two-handed, melee, weapon-group/close, weapon-group/light-blades]
    uses: 2
    settable-values: [size, uses]
    weight: 10
    cost: 500
    die-count: 1
    die-sides: 6
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-bayonet
    name: "Weapon Proficiency (Bayonet)"
    short-name: "Bayonet"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: bayonet
---

# Bayonet

_Simple two-handed melee weapon._ Cost 5 gp; Dmg 1d4 (S), 1d6 (M); Critical x2; Weight 1 lb.; Type Piercing. ^stats

Bayonets are close combat weapons designed to fit into the grooves or muzzles of crossbows and firearms. They allow you to make melee attacks with these weapons but render them temporarily useless as ranged weapons. Attaching or removing a bayonet is a move action.
