---
srd-type: "weapon"
section: "Equipment"
table-name: "Ranseur"
proficiency: "martial"
category: "two-handed"
cost-gp: 10
damage-small: "1d6"
damage-medium: "2d4"
critical: "x3"
weight-lb: 12
damage-type: "Piercing"
special: ["reach", "disarm"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: ranseur
    base: breaks-as-two-handed-hafted
    name: "Ranseur"
    tags: [item, weapon, held, martial, two-handed, melee, reach, disarm, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 120
    cost: 1000
    die-count: 2
    die-sides: 4
    multiplier: 3
    reach: 10
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-ranseur
    name: "Weapon Proficiency (Ranseur)"
    short-name: "Ranseur"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: ranseur
---

# Ranseur

_Martial two-handed melee weapon (reach, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d4 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Cost** 10 gp
- **Weight** 12 lb.

^stats

Similar in appearance to a trident, a ranseur has a single spear at its tip, flanked by a pair of short, curving blades. A ranseur has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe.

With a ranseur, you get a +2 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm an opponent.
