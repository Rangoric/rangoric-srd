---
srd-type: "weapon"
section: "Equipment"
table-name: "Mace, two-handed"
proficiency: "simple"
category: "two-handed"
cost-gp: 20
damage-small: "1d8"
damage-medium: "1d10"
critical: "19–20/x2"
weight-lb: 15
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/hammers]
image: "[[rangoric-art/pictures/two-handed-mace.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: two-handed-mace
    base: breaks-as-two-handed-hafted
    name: "Two-Handed Mace"
    tags: [item, weapon, held, simple, two-handed, melee, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 150
    cost: 2000
    die-count: 1
    die-sides: 10
    threat: 2
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-two-handed-mace
    name: "Weapon Proficiency (Two-Handed Mace)"
    short-name: "Two-Handed Mace"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: two-handed-mace
---

# Two-Handed Mace

_Simple two-handed melee weapon_

![[rangoric-art/pictures/two-handed-mace.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** 19–20/x2
- **Type** Bludgeoning
- **Cost** 20 gp
- **Weight** 15 lb.

^stats

This heavy weapon is designed to do two things well, destroy plate armor and break bones. On a critical hit, it does normal damage to any plate armor (or similar armor like a breastplate) in the area it strikes as well as the usual extra damage to the wearer.
