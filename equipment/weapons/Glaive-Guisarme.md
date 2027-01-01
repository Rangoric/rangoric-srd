---
srd-type: "weapon"
section: "Equipment"
table-name: "Glaive-Guisarme"
proficiency: "martial"
category: "two-handed"
cost-gp: 12
damage-small: "1d8"
damage-medium: "1d10"
critical: "x3"
weight-lb: 10
damage-type: "Slashing"
special: ["brace", "reach"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/glaive-guisarme.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: glaive-guisarme
    base: breaks-as-two-handed-hafted
    name: "Glaive-Guisarme"
    tags: [item, weapon, held, martial, two-handed, melee, brace, reach, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 1200
    die-count: 1
    die-sides: 10
    multiplier: 3
    reach: 10
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-glaive-guisarme
    name: "Weapon Proficiency (Glaive-Guisarme)"
    short-name: "Glaive-Guisarme"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: glaive-guisarme
---

# Glaive-Guisarme

_Martial two-handed melee weapon (brace, reach)_

![[rangoric-art/pictures/glaive-guisarme.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x3
- **Type** Slashing
- **Cost** 12 gp
- **Weight** 10 lb.

^stats

This polearm combines the blade of a [[rangoric-srd/equipment/weapons/Glaive|glaive]] with a wicked hook. A mounted opponent hit by a glaive-guisarme takes a –2 penalty on his [[rangoric-srd/skills/Animal Handling|Animal Handling]] check to stay mounted.

A glaive-guisarme has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe. A glaive-guisarme is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-brace|brace]] weapon.
