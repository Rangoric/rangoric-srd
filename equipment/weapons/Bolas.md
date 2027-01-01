---
srd-type: "weapon"
section: "Equipment"
table-name: "Bolas"
proficiency: "exotic"
category: "ranged"
cost-gp: 5
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
range-ft: 10
weight-lb: 2
damage-type: "Bludgeoning"
special: ["nonlethal", "trip"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: bolas
    base: breaks-as-rope-weapon
    name: "Bolas"
    tags: [item, weapon, held, exotic, ranged, thrown, nonlethal, trip, weapon-group/thrown]
    settable-values: [size]
    weight: 20
    cost: 500
    die-count: 1
    die-sides: 4
    range: 10
    damage-types: [bludgeoning]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-bolas
    name: "Weapon Proficiency (Bolas)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: bolas
---

# Bolas

_Exotic ranged weapon (nonlethal, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Bludgeoning
- **Range** 10 ft.
- **Cost** 5 gp
- **Weight** 2 lb.

^stats

A bolas is a pair of weights, connected by a thin rope or cord. You can use this weapon to make a ranged [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] attack against an opponent. You can’t be tripped during your own trip attempt when using a set of bolas.
