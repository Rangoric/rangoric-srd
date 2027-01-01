---
srd-type: "weapon"
section: "Equipment"
table-name: "Comb, iron"
proficiency: "simple"
category: "light"
cost-gp: 2
damage-small: "1d3"
damage-medium: "1d4"
critical: "x3"
weight-lb: 1
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: iron-comb
    base: breaks-as-light-metal-hafted
    name: "Iron Comb"
    tags: [item, weapon, held, simple, light-weapon, melee, weapon-group/close]
    settable-values: [size, uses]
    weight: 10
    cost: 200
    die-count: 1
    die-sides: 4
    multiplier: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-iron-comb
    name: "Weapon Proficiency (Iron Comb)"
    short-name: "Iron Comb"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: iron-comb
---

# Iron Comb

_Simple light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x3
- **Type** Piercing
- **Cost** 2 gp
- **Weight** 1 lb.

^stats

(_Tie Su Zi_): This large iron comb features sharp teeth, and although it can be worn in the hair, it is normally gripped and used to punch with, inflicting puncture wounds.
