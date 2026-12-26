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

_Martial light melee weapon._ Cost 10 gp; Dmg 1d4 (S), 1d6 (M); Critical 19–20/x2; Weight 2 lb.; Type Piercing. ^stats
