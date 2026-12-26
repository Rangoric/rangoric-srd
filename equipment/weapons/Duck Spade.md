---
srd-type: "weapon"
section: "Equipment"
table-name: "Spade, duck"
proficiency: "martial"
category: "light"
cost-gp: 15
damage-small: "1d4"
damage-medium: "1d6"
critical: "19-20/x2"
weight-lb: 3
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/light-blades]
cards:
  - id: duck-spade
    base: breaks-as-light-blade
    name: "Duck Spade"
    tags: [item, weapon, held, martial, light-weapon, melee, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 30
    cost: 1500
    die-count: 1
    die-sides: 6
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-duck-spade
    name: "Weapon Proficiency (Duck Spade)"
    short-name: "Duck Spade"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: duck-spade
---

# Duck Spade

_Martial light melee weapon._ Cost 15 gp; Dmg 1d4 (S), 1d6 (M); Critical 19-20/x2; Weight 3 lb.; Type Slashing. ^stats

(_Yuen Yang Chan_): More akin to a large-bladed, all-metal handaxe than a spade, the duck spade is an effective slashing weapon, and is normally used in pairs.
