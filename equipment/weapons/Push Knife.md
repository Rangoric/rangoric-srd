---
srd-type: "weapon"
section: "Equipment"
table-name: "Knife, push"
proficiency: "simple"
category: "unarmed"
cost-gp: 1
damage-small: "1d2"
damage-medium: "1d3"
critical: "x3"
weight-lb: 0.5
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/close]
cards:
  - id: push-knife
    base: breaks-as-light-blade
    name: "Push Knife"
    tags: [item, weapon, held, simple, light-weapon, melee, unarmed, weapon-group/close]
    settable-values: [size, uses]
    weight: 5
    cost: 100
    die-count: 1
    die-sides: 3
    multiplier: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-push-knife
    name: "Weapon Proficiency (Push Knife)"
    short-name: "Push Knife"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: push-knife
---

# Push Knife

_Simple light unarmed attack._ Cost 1 gp; Dmg 1d2 (S), 1d3 (M); Critical x3; Weight 1/2 lb.; Type Piercing. ^stats

(_Chi Shou_): Smaller than a punch dagger, the push knife is easily concealed, even in the palm of the hand. It is normally gripped in the palm, with the small punching blade projecting from between the user’s fingers. A strike with a push knife is considered an unarmed attack.

This weapon uses the light blade row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
