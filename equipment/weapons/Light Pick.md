---
srd-type: "weapon"
section: "Equipment"
table-name: "Pick, light"
proficiency: "martial"
category: "light"
cost-gp: 4
damage-small: "1d3"
damage-medium: "1d4"
critical: "x4"
weight-lb: 3
damage-type: "Piercing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: light-pick
    base: breaks-as-light-hafted
    name: "Light Pick"
    tags: [item, weapon, held, martial, light-weapon, melee, weapon-group/axes]
    settable-values: [size, uses]
    weight: 30
    cost: 400
    die-count: 1
    die-sides: 4
    multiplier: 4
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-light-pick
    name: "Weapon Proficiency (Light Pick)"
    short-name: "Light Pick"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: light-pick
---

# Light Pick

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x4
- **Type** Piercing
- **Cost** 4 gp
- **Weight** 3 lb.

^stats

This weapon, adapted from the pickaxe tool, has a head with a slightly curved, armor-piercing spike and a hammerlike counterweight.
