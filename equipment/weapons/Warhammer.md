---
srd-type: "weapon"
section: "Equipment"
table-name: "Warhammer"
proficiency: "martial"
category: "one-handed"
cost-gp: 12
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 5
damage-type: "Bludgeoning"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: warhammer
    base: breaks-as-one-handed-hafted
    name: "Warhammer"
    tags: [item, weapon, held, martial, one-handed, melee, weapon-group/hammers]
    settable-values: [size, uses]
    weight: 50
    cost: 1200
    die-count: 1
    die-sides: 8
    multiplier: 3
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-warhammer
    name: "Weapon Proficiency (Warhammer)"
    short-name: "Warhammer"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: warhammer
---

# Warhammer

_Martial one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Bludgeoning
- **Cost** 12 gp
- **Weight** 5 lb.

^stats

This weapon consists of a wooden haft and a heavy, metal head. The head may be single (like a carpenter’s hammer) or double (like a sledgehammer). The haft is long enough that you may wield it one- or two-handed. Though heavy and relatively slow to wield, warhammers are capable of delivering immense blows, crushing armor and flesh alike.
