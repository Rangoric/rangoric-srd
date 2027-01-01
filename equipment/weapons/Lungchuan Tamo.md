---
srd-type: "weapon"
section: "Equipment"
table-name: "Lungchuan Tamo"
proficiency: "martial"
category: "light"
cost-gp: 5
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
range-ft: 10
weight-lb: 1
damage-type: "Piercing or slashing"
special: ["monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/monk, weapon-group/thrown, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: lungchuan-tamo
    base: breaks-as-light-blade
    name: "Lungchuan Tamo"
    tags: [item, weapon, held, martial, light-weapon, monk, weapon-group/monk, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 10
    cost: 500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: lungchuan-tamo-melee-piercing
            name: "Melee, piercing"
            tags: [melee]
            die-count: 1
            die-sides: 4
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: lungchuan-tamo-melee-slashing
            name: "Melee, slashing"
            tags: [melee]
            die-count: 1
            die-sides: 4
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: lungchuan-tamo-thrown-piercing
            name: "Thrown, piercing"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            range: 10
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
          - id: lungchuan-tamo-thrown-slashing
            name: "Thrown, slashing"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            range: 10
            damage-types: [slashing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-lungchuan-tamo
    name: "Weapon Proficiency (Lungchuan Tamo)"
    short-name: "Lungchuan Tamo"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: lungchuan-tamo
---

# Lungchuan Tamo

_Martial light melee weapon (monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Piercing or slashing
- **Range** 10 ft.
- **Cost** 5 gp
- **Weight** 1 lb.

^stats

What appears to be an ordinary baton sheaths a pair of matching slender-bladed daggers, perfectly balanced throwing blades.

A lungchuan tamo is a special [[rangoric-srd/classes/Monk|monk]] weapon.

This weapon uses the light blade row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
