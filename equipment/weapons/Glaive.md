---
srd-type: "weapon"
section: "Equipment"
table-name: "Glaive"
proficiency: "martial"
category: "two-handed"
cost-gp: 8
damage-small: "1d8"
damage-medium: "1d10"
critical: "x3"
weight-lb: 10
damage-type: "Slashing"
special: ["reach"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/glaive.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: glaive
    base: breaks-as-two-handed-hafted
    name: "Glaive"
    tags: [item, weapon, held, martial, two-handed, melee, reach, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 800
    die-count: 1
    die-sides: 10
    multiplier: 3
    reach: 10
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-glaive
    name: "Weapon Proficiency (Glaive)"
    short-name: "Glaive"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: glaive
---

# Glaive

_Martial two-handed melee weapon (reach)_

![[rangoric-art/pictures/glaive.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x3
- **Type** Slashing
- **Cost** 8 gp
- **Weight** 10 lb.

^stats

A glaive is a simple blade, mounted to the end of a pole about 7 feet in length. A glaive has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe.
