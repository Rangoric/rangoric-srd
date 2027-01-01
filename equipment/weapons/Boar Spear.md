---
srd-type: "weapon"
section: "Equipment"
table-name: "Boar Spear"
proficiency: "simple"
category: "two-handed"
cost-gp: 5
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
weight-lb: 8
damage-type: "Piercing"
special: ["brace"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/spears]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: boar-spear
    base: breaks-as-two-handed-hafted
    name: "Boar Spear"
    tags: [item, weapon, held, simple, two-handed, melee, brace, weapon-group/spears]
    uses: 2
    settable-values: [size, uses]
    weight: 80
    cost: 500
    die-count: 1
    die-sides: 8
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-boar-spear
    name: "Weapon Proficiency (Boar Spear)"
    short-name: "Boar Spear"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: boar-spear
---

# Boar Spear

_Simple two-handed melee weapon (brace)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Piercing
- **Cost** 5 gp
- **Weight** 8 lb.

^stats

This spear with a spiraling blade has a metal crossbar approximately halfway down its length. If you ready a boar spear against a charge and your attack hits, you get a +2 shield bonus to your AC against that creature until your next turn.

A boar spear is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-brace|brace]] weapon.
