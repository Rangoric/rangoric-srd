---
srd-type: "weapon"
section: "Equipment"
table-name: "Rhomphaia"
proficiency: "martial"
category: "two-handed"
cost-gp: 15
damage-small: "1d6"
damage-medium: "2d4"
critical: "x3"
weight-lb: 10
damage-type: "Piercing or slashing"
special: ["reach"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: rhomphaia
    base: breaks-as-two-handed-hafted
    name: "Rhomphaia"
    tags: [item, weapon, held, martial, two-handed, melee, reach, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 1500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: rhomphaia-piercing
            name: "Piercing"
            die-count: 2
            die-sides: 4
            multiplier: 3
            reach: 10
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: rhomphaia-slashing
            name: "Slashing"
            die-count: 2
            die-sides: 4
            multiplier: 3
            reach: 10
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-rhomphaia
    name: "Weapon Proficiency (Rhomphaia)"
    short-name: "Rhomphaia"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: rhomphaia
---

# Rhomphaia

_Martial two-handed melee weapon (reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d4 (Small 1d6)
- **Critical** x3
- **Type** Piercing or slashing
- **Cost** 15 gp
- **Weight** 10 lb.

^stats

This weapon is an early polearm consisting of a long, single-edged blade attached to a sturdy staff, sometimes slightly curved. It serves as both a cutting and a thrusting weapon.

A rhomphaia has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe. If you use a ready action to set a rhomphaia against a charge, you deal double damage on a successful hit against a charging character. A rhomphaia is [[rangoric-srd/equipment/Fragile (Quality)|fragile]].
