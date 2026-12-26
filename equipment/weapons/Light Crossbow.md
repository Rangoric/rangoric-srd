---
srd-type: "weapon"
section: "Equipment"
table-name: "Crossbow, light"
proficiency: "simple"
category: "ranged"
cost-gp: 35
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
range-ft: 80
weight-lb: 4
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Crossbow Bolts|Crossbow Bolts]]"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/crossbows]
cards:
  - id: light-crossbow
    base: breaks-as-projectile-weapon
    name: "Light Crossbow"
    tags: [item, weapon, held, simple, ranged, projectile, weapon-group/crossbows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/crossbow-bolts
    weight: 40
    cost: 3500
    die-count: 1
    die-sides: 8
    threat: 2
    range: 80
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-no-strength-damage
  - id: weapon-proficiency-light-crossbow
    name: "Weapon Proficiency (Light Crossbow)"
    short-name: "Light Crossbow"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: light-crossbow
---

# Light Crossbow

_Simple ranged weapon._ Cost 35 gp; Dmg 1d6 (S), 1d8 (M); Critical 19–20/x2; Range Increment 80 ft.; Weight 4 lb.; Type Piercing. ^stats

You draw a light crossbow back by pulling a lever. Loading a light crossbow is a move action that provokes attacks of opportunity.

Normally, operating a light crossbow requires two hands. However, you can shoot, but not load, a light crossbow with one hand at a –2 penalty on attack rolls. You can shoot a light crossbow with each hand, but you take a penalty on attack rolls as if attacking with two light weapons. This penalty is cumulative with the penalty for one-handed firing.
