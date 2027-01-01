---
srd-type: "weapon"
section: "Equipment"
table-name: "Flying blade"
proficiency: "exotic"
category: "two-handed"
cost-gp: 40
damage-small: "1d10"
damage-medium: "1d12"
critical: "x3"
weight-lb: 12
damage-type: "Slashing"
special: ["performance", "reach"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: flying-blade
    base: breaks-as-two-handed-metal-hafted
    name: "Flying Blade"
    tags: [item, weapon, held, exotic, two-handed, melee, performance-weapon, reach, weapon-group/flails]
    uses: 2
    settable-values: [size, uses]
    weight: 120
    cost: 4000
    die-count: 1
    die-sides: 12
    multiplier: 3
    reach: 10
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-flying-blade
    name: "Weapon Proficiency (Flying Blade)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: flying-blade
---

# Flying Blade

_Exotic two-handed melee weapon (performance, reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d12 (Small 1d10)
- **Critical** x3
- **Type** Slashing
- **Cost** 40 gp
- **Weight** 12 lb.

^stats

A flying blade is a large, crescent-shaped blade anchored to a 10-foot chain. You fight with a flying blade by spinning it about your head or by snapping it toward an opponent. The flying blade is a clumsy weapon and receives a –2 penalty on attack rolls, but when you make attacks of opportunity provoked by movement, you receive a +2 bonus on attack rolls instead of the penalty.

A flying blade has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe. A flying blade is a [[rangoric-srd/equipment/Performance (Quality)|performance weapon]].

This weapon uses the two-handed metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
