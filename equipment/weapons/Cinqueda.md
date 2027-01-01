---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, cinqueda"
proficiency: "martial"
category: "light"
cost-gp: 15
damage-small: "1d4"
damage-medium: "2d3"
critical: "x3"
weight-lb: 3
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: cinqueda
    base: breaks-as-light-blade
    name: "Cinqueda"
    tags: [item, weapon, held, martial, light-weapon, melee, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 30
    cost: 1500
    die-count: 2
    die-sides: 3
    multiplier: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-cinqueda
    name: "Weapon Proficiency (Cinqueda)"
    short-name: "Cinqueda"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: cinqueda
---

# Cinqueda

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d3 (Small 1d4)
- **Critical** x3
- **Type** Piercing
- **Cost** 15 gp
- **Weight** 3 lb.

^stats

This is the classic “five-finger” Italian shortsword. The base of its blade is as broad as a hand, tapering quickly up to a narrow point.
