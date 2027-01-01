---
srd-type: "weapon"
section: "Equipment"
table-name: "Naginata"
proficiency: "martial"
category: "two-handed"
cost-gp: 35
damage-small: "1d6"
damage-medium: "1d8"
critical: "x4"
weight-lb: 9
damage-type: "Slashing"
special: ["reach"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/pole-arms, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: naginata
    base: breaks-as-two-handed-hafted
    name: "Naginata"
    tags: [item, weapon, held, martial, two-handed, melee, reach, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 90
    cost: 3500
    die-count: 1
    die-sides: 8
    multiplier: 4
    reach: 10
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-naginata
    name: "Weapon Proficiency (Naginata)"
    short-name: "Naginata"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: naginata
---

# Naginata

_Martial two-handed melee weapon (reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x4
- **Type** Slashing
- **Cost** 35 gp
- **Weight** 9 lb.

^stats

The naginata consists of a 6-foot staff affixed to a 2-foot-long, swordlike slightly curved blade. The shaft is designed to keep the wielder out of reach from swords and shorter weapons. A naginata has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe.
