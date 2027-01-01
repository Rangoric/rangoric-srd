---
srd-type: "weapon"
section: "Equipment"
table-name: "Wooden Stake"
proficiency: "simple"
category: "light"
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
range-ft: 10
weight-lb: 1
damage-type: "Piercing"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/close, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: wooden-stake
    base: breaks-as-light-hafted
    name: "Wooden Stake"
    tags: [item, weapon, held, simple, light-weapon, weapon-group/close, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 10
    cost: 0
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: wooden-stake-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 4
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: wooden-stake-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            range: 10
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-wooden-stake
    name: "Weapon Proficiency (Wooden Stake)"
    short-name: "Wooden Stake"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: wooden-stake
---

# Wooden Stake

_Simple light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Piercing
- **Range** 10 ft.
- **Cost** —
- **Weight** 1 lb.

^stats

This close combat weapon is just a sharpened piece of wood. [[rangoric-srd/equipment/gear/Iron Spike|Iron spikes]] used as weapons deal damage as wooden stakes.

A wooden stake can be thrown.
