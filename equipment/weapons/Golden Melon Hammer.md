---
srd-type: "weapon"
section: "Equipment"
table-name: "Hammer, golden melon"
proficiency: "simple"
category: "two-handed"
cost-gp: 15
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 14
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: golden-melon-hammer
    base: breaks-as-two-handed-hafted
    name: "Golden Melon Hammer"
    tags: [item, weapon, held, simple, two-handed, melee, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 140
    cost: 1500
    die-count: 1
    die-sides: 8
    multiplier: 3
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-golden-melon-hammer
    name: "Weapon Proficiency (Golden Melon Hammer)"
    short-name: "Golden Melon Hammer"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: golden-melon-hammer
---

# Golden Melon Hammer

_Simple two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Bludgeoning
- **Cost** 15 gp
- **Weight** 14 lb.

^stats

This short rod bears a large faceted iron head. It is slightly heavier than a mace and deals tremendous, crushing blows to its targets.
