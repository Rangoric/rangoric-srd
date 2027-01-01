---
srd-type: "weapon"
section: "Equipment"
table-name: "Pata"
proficiency: "exotic"
category: "light"
cost-gp: 14
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
weight-lb: 3
damage-type: "Piercing"
special: ["performance"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/axes, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: pata
    base: breaks-as-light-blade
    name: "Pata"
    tags: [item, weapon, held, exotic, light-weapon, melee, performance-weapon, weapon-group/axes, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 30
    cost: 1400
    die-count: 1
    die-sides: 6
    multiplier: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-pata
    name: "Weapon Proficiency (Pata)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: pata
---

# Pata

_Exotic light melee weapon (performance)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x3
- **Type** Piercing
- **Cost** 14 gp
- **Weight** 3 lb.

^stats

An evolution of the punching dagger, the pata is a short sword that ends in a full, fingerless gauntlet hilt. You punch rather than stab with the weapon, allowing you to put more force behind each strike. While wearing a pata, you cannot use that hand for anything else. A pata provides a +10 bonus to your CMD against being [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarmed]].

A pata is a [[rangoric-srd/equipment/Performance (Quality)|performance weapon]].
