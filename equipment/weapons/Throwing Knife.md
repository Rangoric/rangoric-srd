---
srd-type: "weapon"
section: "Equipment"
table-name: "Knife, throwing"
proficiency: "simple"
category: "ranged"
cost-gp: 1
damage-small: "1d2"
damage-medium: "1d3"
critical: "x2"
range-ft: 10
weight-lb: 0.5
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: throwing-knife
    base: breaks-as-light-blade
    name: "Throwing Knife"
    tags: [item, weapon, held, simple, ranged, thrown, weapon-group/light-blades]
    settable-values: [size]
    weight: 5
    cost: 100
    die-count: 1
    die-sides: 3
    range: 10
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-throwing-knife
    name: "Weapon Proficiency (Throwing Knife)"
    short-name: "Throwing Knife"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: throwing-knife
---

# Throwing Knife

_Simple ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x2
- **Type** Piercing
- **Range** 10 ft.
- **Cost** 1 gp
- **Weight** 1/2 lb.

^stats

Easily concealed, this needle-like blade is approximately four inches in length. The lightweight, fluid nature of these weapons allows the wielder to throw two at a time from his primary weapon hand.

This weapon uses the light blade row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
