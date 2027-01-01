---
srd-type: "weapon"
section: "Equipment"
table-name: "Longspear"
proficiency: "simple"
category: "two-handed"
cost-gp: 5
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 9
damage-type: "Piercing"
special: ["reach", "brace"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/spears]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: longspear
    base: breaks-as-two-handed-hafted
    name: "Longspear"
    tags: [item, weapon, held, simple, two-handed, melee, reach, brace, weapon-group/spears]
    uses: 2
    settable-values: [size, uses]
    weight: 90
    cost: 500
    die-count: 1
    die-sides: 8
    multiplier: 3
    reach: 10
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-longspear
    name: "Weapon Proficiency (Longspear)"
    short-name: "Longspear"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: longspear
---

# Longspear

_Simple two-handed melee weapon (reach, brace)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Cost** 5 gp
- **Weight** 9 lb.

^stats

A longspear is about 8 feet in length. A longspear has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe. If you use a ready action to set a longspear against a charge, you deal double damage on a successful hit against a charging character.
