---
srd-type: "weapon"
section: "Equipment"
table-name: "Tepoztopilli"
proficiency: "martial"
category: "two-handed"
cost-gp: 8
damage-small: "1d8"
damage-medium: "1d10"
critical: "19–20/x2"
weight-lb: 8
damage-type: "Piercing or slashing"
special: ["reach"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: tepoztopilli
    base: breaks-as-two-handed-hafted
    name: "Tepoztopilli"
    tags: [item, weapon, held, martial, two-handed, melee, reach, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 80
    cost: 800
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: tepoztopilli-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 10
            threat: 2
            reach: 10
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: tepoztopilli-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 10
            threat: 2
            reach: 10
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-tepoztopilli
    name: "Weapon Proficiency (Tepoztopilli)"
    short-name: "Tepoztopilli"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: tepoztopilli
---

# Tepoztopilli

_Martial two-handed melee weapon (reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** 19–20/x2
- **Type** Piercing or slashing
- **Cost** 8 gp
- **Weight** 8 lb.

^stats

The head of this wooden polearm is edged with jagged bits obsidian, glass, teeth, or similar materials. The wide head serves well for both piercing and slashing attacks.

A tepoztopilli has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe. A tepoztopilli is [[rangoric-srd/equipment/Fragile (Quality)|fragile]].
