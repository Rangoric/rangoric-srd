---
srd-type: "weapon"
section: "Equipment"
table-name: "Sibat"
proficiency: "martial"
category: "one-handed"
cost-gp: 2
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
range-ft: 10
weight-lb: 2
damage-type: "Piercing or slashing"
special: ["grapple"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/spears, weapon-group/thrown, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: sibat
    base: breaks-as-one-handed-hafted
    name: "Sibat"
    tags: [item, weapon, held, martial, one-handed, grapple, weapon-group/spears, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 20
    cost: 200
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: sibat-melee-piercing
            name: "Melee, piercing"
            tags: [melee]
            die-count: 1
            die-sides: 6
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: sibat-melee-slashing
            name: "Melee, slashing"
            tags: [melee]
            die-count: 1
            die-sides: 6
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: sibat-thrown-piercing
            name: "Thrown, piercing"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 6
            multiplier: 3
            range: 10
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
          - id: sibat-thrown-slashing
            name: "Thrown, slashing"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 6
            multiplier: 3
            range: 10
            damage-types: [slashing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-sibat
    name: "Weapon Proficiency (Sibat)"
    short-name: "Sibat"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: sibat
---

# Sibat

_Martial one-handed melee weapon (grapple)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x3
- **Type** Piercing or slashing
- **Range** 10 ft.
- **Cost** 2 gp
- **Weight** 2 lb.

^stats

This weapon is similar to a [[rangoric-srd/equipment/weapons/Shortspear|shortspear]] with a flexible rattan or bamboo shaft and an elaborately barbed head. On a critical hit, the spear grabs flesh or armor, and a sibat has the [[rangoric-srd/equipment/Equipment Weapons#^weapon-grapple|grapple]] feature. A sibat can be thrown.
