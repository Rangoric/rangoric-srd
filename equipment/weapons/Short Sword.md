---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, short"
proficiency: "martial"
category: "light"
cost-gp: 10
damage-small: "1d4"
damage-medium: "1d6"
critical: "19–20/x2"
weight-lb: 2
damage-type: "Piercing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: short-sword
    base: breaks-as-light-blade
    name: "Short Sword"
    tags: [item, weapon, held, martial, light-weapon, melee, elf-paragon-focus-weapon, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 1000
    die-count: 1
    die-sides: 6
    threat: 2
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-short-sword
    name: "Weapon Proficiency (Short Sword)"
    short-name: "Short Sword"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: short-sword
---

# Short Sword

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 19–20/x2
- **Type** Piercing
- **Cost** 10 gp
- **Weight** 2 lb.

^stats
