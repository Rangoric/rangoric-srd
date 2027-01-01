---
srd-type: "weapon"
section: "Equipment"
table-name: "Greatsword"
proficiency: "martial"
category: "two-handed"
cost-gp: 50
damage-small: "1d10"
damage-medium: "2d6"
critical: "19–20/x2"
weight-lb: 8
damage-type: "Slashing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: greatsword
    base: breaks-as-two-handed-blade
    name: "Greatsword"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/heavy-blades]
    uses: 2
    settable-values: [size, uses]
    weight: 80
    cost: 5000
    die-count: 2
    die-sides: 6
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-greatsword
    name: "Weapon Proficiency (Greatsword)"
    short-name: "Greatsword"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: greatsword
---

# Greatsword

_Martial two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d6 (Small 1d10)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 50 gp
- **Weight** 8 lb.

^stats

This immense two-handed sword is about 5 feet in length.
