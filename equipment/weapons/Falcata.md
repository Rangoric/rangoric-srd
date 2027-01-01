---
srd-type: "weapon"
section: "Equipment"
table-name: "Falcata"
proficiency: "exotic"
category: "one-handed"
cost-gp: 18
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x3"
weight-lb: 4
damage-type: "Slashing"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: falcata
    base: breaks-as-one-handed-blade
    name: "Falcata"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 40
    cost: 1800
    die-count: 1
    die-sides: 8
    threat: 2
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-falcata
    name: "Weapon Proficiency (Falcata)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: falcata
---

# Falcata

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x3
- **Type** Slashing
- **Cost** 18 gp
- **Weight** 4 lb.

^stats

This heavy blade has a single sharp, concave edge and a hook-shaped hilt. Its shape distributes the weight to give it the momentum of an axe with the cutting edge of a sword.
