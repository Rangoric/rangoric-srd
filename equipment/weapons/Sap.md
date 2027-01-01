---
srd-type: "weapon"
section: "Equipment"
table-name: "Sap"
proficiency: "martial"
category: "light"
cost-gp: 1
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 2
damage-type: "Bludgeoning"
special: ["nonlethal"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: sap
    base: breaks-as-light-metal-hafted
    name: "Sap"
    tags: [item, weapon, held, martial, light-weapon, melee, nonlethal, weapon-group/close]
    settable-values: [size, uses]
    weight: 20
    cost: 100
    die-count: 1
    die-sides: 6
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-sap
    name: "Weapon Proficiency (Sap)"
    short-name: "Sap"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: sap
---

# Sap

_Martial light melee weapon (nonlethal)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 1 gp
- **Weight** 2 lb.

^stats

This weapon consists of a soft wrapping around a hard, dense core, typically a leather sheath around a lead rod. The head is wider than the handle and designed to spread out the force of the blow, making it less likely to draw blood or break bones.
