---
srd-type: "weapon"
section: "Equipment"
table-name: "Javelin"
proficiency: "simple"
category: "ranged"
cost-gp: 1
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
range-ft: 30
weight-lb: 2
damage-type: "Piercing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/spears, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: javelin
    base: breaks-as-one-handed-hafted
    name: "Javelin"
    tags: [item, weapon, held, simple, ranged, thrown, weapon-group/spears, weapon-group/thrown]
    settable-values: [size]
    weight: 20
    cost: 100
    die-count: 1
    die-sides: 6
    range: 30
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-javelin
    name: "Weapon Proficiency (Javelin)"
    short-name: "Javelin"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: javelin
---

# Javelin

_Simple ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Piercing
- **Range** 30 ft.
- **Cost** 1 gp
- **Weight** 2 lb.

^stats

A javelin is a thin throwing spear. Since it is not designed for melee, you are treated as nonproficient with it and take a –4 penalty on attack rolls if you use a javelin as a melee weapon.

This weapon uses the one-handed hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
