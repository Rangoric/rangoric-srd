---
srd-type: "weapon"
section: "Equipment"
table-name: "Longsword"
proficiency: "martial"
category: "one-handed"
cost-gp: 15
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
weight-lb: 4
damage-type: "Slashing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/longsword.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: longsword
    base: breaks-as-one-handed-blade
    name: "Longsword"
    tags: [item, weapon, held, martial, one-handed, melee, elf-paragon-focus-weapon, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 40
    cost: 1500
    die-count: 1
    die-sides: 8
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-longsword
    name: "Weapon Proficiency (Longsword)"
    short-name: "Longsword"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: longsword
---

# Longsword

_Martial one-handed melee weapon_

![[rangoric-art/pictures/longsword.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 15 gp
- **Weight** 4 lb.

^stats

This sword is about 3-1/2 feet in length.
