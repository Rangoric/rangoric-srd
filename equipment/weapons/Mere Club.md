---
srd-type: "weapon"
section: "Equipment"
table-name: "Mere club"
proficiency: "simple"
category: "one-handed"
cost-gp: 2
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: 2
damage-type: "Bludgeoning or piercing"
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/close, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: mere-club
    base: breaks-as-one-handed-hafted
    name: "Mere Club"
    tags: [item, weapon, held, simple, one-handed, melee, weapon-group/close, weapon-group/hammers]
    settable-values: [size, uses]
    weight: 20
    cost: 200
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: mere-club-bludgeoning
            name: "Bludgeoning"
            die-count: 1
            die-sides: 4
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: mere-club-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 4
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-mere-club
    name: "Weapon Proficiency (Mere Club)"
    short-name: "Mere Club"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: mere-club
---

# Mere Club

_Simple one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Bludgeoning or piercing
- **Cost** 2 gp
- **Weight** 2 lb.

^stats

Traditionally made of sturdy carved stone, a mere (MEH-reh) is a short, flat-sided, sharp-pointed club.

A mere club is [[rangoric-srd/equipment/Fragile (Quality)|fragile]].
