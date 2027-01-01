---
srd-type: "weapon"
section: "Equipment"
table-name: "Tonfa"
proficiency: "martial"
category: "light"
cost-gp: 1
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 1
damage-type: "Bludgeoning"
special: ["blocking", "monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/close, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: tonfa
    base: breaks-as-light-hafted
    name: "Tonfa"
    tags: [item, weapon, held, martial, light-weapon, melee, blocking, monk, weapon-group/close, weapon-group/monk]
    settable-values: [size, uses]
    weight: 10
    cost: 100
    die-count: 1
    die-sides: 6
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-tonfa
    name: "Weapon Proficiency (Tonfa)"
    short-name: "Tonfa"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: tonfa
---

# Tonfa

_Martial light melee weapon (blocking, monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 1 gp
- **Weight** 1 lb.

^stats

These L-shaped fighting sticks are good for striking and blocking combinations. The wielder holds the handle and either spins the stick or strikes with the stick covering the forearm.

A tonfa is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-blocking|blocking]] weapon. A tonfa is a special [[rangoric-srd/classes/Monk|monk]] weapon.
