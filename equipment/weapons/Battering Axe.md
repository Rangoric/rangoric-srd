---
srd-type: "weapon"
section: "Equipment"
table-name: "Axe, battering"
proficiency: "exotic"
category: "two-handed"
cost-gp: 200
damage-medium: "3d6"
critical: "x3"
weight-lb: 40
damage-type: "Piercing and slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: battering-axe
    base: breaks-as-two-handed-hafted
    name: "Battering Axe"
    tags: [item, weapon, held, exotic, two-handed, melee, weapon-group/axes]
    uses: 2
    settable-values: [size, uses]
    weight: 400
    cost: 20000
    die-count: 3
    die-sides: 6
    multiplier: 3
    damage-types: [piercing, slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-battering-axe
    name: "Weapon Proficiency (Battering Axe)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: battering-axe
---

# Battering Axe

_Exotic two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 3d6 (Small —)
- **Critical** x3
- **Type** Piercing and slashing
- **Cost** 200 gp
- **Weight** 40 lb.

^stats
