---
srd-type: "weapon"
section: "Equipment"
table-name: "Quadrens"
proficiency: "exotic"
category: "light"
cost-gp: 8
damage-small: "1d4"
damage-medium: "1d6"
critical: "19–20/x2"
weight-lb: 2
damage-type: "Piercing"
special: ["performance"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: quadrens
    base: breaks-as-light-blade
    name: "Quadrens"
    tags: [item, weapon, held, exotic, light-weapon, melee, performance-weapon, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 800
    die-count: 1
    die-sides: 6
    threat: 2
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-quadrens
    name: "Weapon Proficiency (Quadrens)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: quadrens
---

# Quadrens

_Exotic light melee weapon (performance)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 19–20/x2
- **Type** Piercing
- **Cost** 8 gp
- **Weight** 2 lb.

^stats

A quadrens looks like a dagger, but with four spikes mounted in a square pattern in place of a blade. When you score a critical hit with a quadrens, the resulting gaping wound causes 1 point of [[rangoric-srd/rules/Special Abilities and Conditions#^bleed|bleed]] damage.

A quadrens is a [[rangoric-srd/equipment/Performance (Quality)|performance weapon]].
