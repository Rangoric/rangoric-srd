---
srd-type: "weapon"
section: "Equipment"
table-name: "Battleaxe"
proficiency: "martial"
category: "one-handed"
cost-gp: 10
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 6
damage-type: "Slashing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/battleaxe.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: battleaxe
    base: breaks-as-one-handed-hafted
    name: "Battleaxe"
    tags: [item, weapon, held, martial, one-handed, melee, weapon-group/axes]
    settable-values: [size, uses]
    weight: 60
    cost: 1000
    die-count: 1
    die-sides: 8
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-battleaxe
    name: "Weapon Proficiency (Battleaxe)"
    short-name: "Battleaxe"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: battleaxe
---

# Battleaxe

_Martial one-handed melee weapon_

![[rangoric-art/pictures/battleaxe.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Slashing
- **Cost** 10 gp
- **Weight** 6 lb.

^stats

The handle of this axe is long enough that you can wield it one-handed or two-handed. The head may have one blade or two, with blade shapes ranging from half-moons to squared edges like narrower versions of woodcutting axes. The wooden haft may be protected and strengthened with metal bands called langets.
