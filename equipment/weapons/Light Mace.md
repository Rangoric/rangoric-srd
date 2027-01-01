---
srd-type: "weapon"
section: "Equipment"
table-name: "Mace, light"
proficiency: "simple"
category: "light"
cost-gp: 5
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 4
damage-type: "Bludgeoning"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: light-mace
    base: breaks-as-light-hafted
    name: "Light Mace"
    tags: [item, weapon, held, simple, light-weapon, melee, weapon-group/hammers]
    settable-values: [size, uses]
    weight: 40
    cost: 500
    die-count: 1
    die-sides: 6
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-light-mace
    name: "Weapon Proficiency (Light Mace)"
    short-name: "Light Mace"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: light-mace
---

# Light Mace

_Simple light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 5 gp
- **Weight** 4 lb.

^stats

A mace is made up of an ornate metal head attached to a simple wooden or metal shaft. The mace’s head is usually flanged to cause more pain or damage. Some more primitive maces are made with stone bound to a wooden haft with leather straps.
