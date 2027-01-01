---
srd-type: "weapon"
section: "Equipment"
table-name: "Handaxe"
proficiency: "martial"
category: "light"
cost-gp: 6
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
weight-lb: 3
damage-type: "Slashing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: handaxe
    base: breaks-as-light-hafted
    name: "Handaxe"
    tags: [item, weapon, held, martial, light-weapon, melee, weapon-group/axes]
    settable-values: [size, uses]
    weight: 30
    cost: 600
    die-count: 1
    die-sides: 6
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-handaxe
    name: "Weapon Proficiency (Handaxe)"
    short-name: "Handaxe"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: handaxe
---

# Handaxe

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x3
- **Type** Slashing
- **Cost** 6 gp
- **Weight** 3 lb.

^stats

This one-handed axe is short (roughly 1 foot long) and designed for use with one hand. Unlike throwing axes, it is not well balanced for a graceful tumbling motion, and is instead heavier at its head. Tomahawks, war hatchets, and other such names usually refer to hand axes.
