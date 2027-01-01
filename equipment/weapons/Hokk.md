---
srd-type: "weapon"
section: "Equipment"
table-name: "Hokk"
proficiency: "exotic"
category: "one-handed"
cost-gp: 10
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
weight-lb: 3
damage-type: "Slashing"
special: ["trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: hokk
    base: breaks-as-one-handed-hafted
    name: "Hokk"
    tags: [item, weapon, held, exotic, one-handed, melee, trip, disarm, weapon-group/axes]
    settable-values: [size, uses]
    weight: 30
    cost: 1000
    die-count: 1
    die-sides: 6
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-hokk
    name: "Weapon Proficiency (Hokk)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: hokk
---

# Hokk

_Exotic one-handed melee weapon (trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x3
- **Type** Slashing
- **Cost** 10 gp
- **Weight** 3 lb.

^stats

The hokk is a small exotic melee weapon, consisting of a semicircular blade affixed with a crossbar hilt. Small hooks extend from the blade where it meets the handle. The hokk can be used to disarm an opponent in melee.
