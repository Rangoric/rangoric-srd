---
srd-type: "weapon"
section: "Equipment"
table-name: "Mace, heavy"
proficiency: "simple"
category: "one-handed"
cost-gp: 12
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
weight-lb: 8
damage-type: "Bludgeoning"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/hammers]
image: "[[rangoric-art/pictures/heavy-mace.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: heavy-mace
    base: breaks-as-one-handed-hafted
    name: "Heavy Mace"
    tags: [item, weapon, held, simple, one-handed, melee, weapon-group/hammers]
    settable-values: [size, uses]
    weight: 80
    cost: 1200
    die-count: 1
    die-sides: 8
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-heavy-mace
    name: "Weapon Proficiency (Heavy Mace)"
    short-name: "Heavy Mace"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: heavy-mace
---

# Heavy Mace

_Simple one-handed melee weapon_

![[rangoric-art/pictures/heavy-mace.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 12 gp
- **Weight** 8 lb.

^stats

A heavy mace has a larger head and a longer handle than a normal mace.
