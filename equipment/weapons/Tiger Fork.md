---
srd-type: "weapon"
section: "Equipment"
table-name: "Fork, tiger"
proficiency: "martial"
category: "two-handed"
cost-gp: 15
damage-small: "1d8"
damage-medium: "1d10"
critical: "x2"
range-ft: 20
weight-lb: 15
damage-type: "Piercing"
special: ["brace", "monk"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/monk, weapon-group/pole-arms, weapon-group/spears, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: tiger-fork
    base: breaks-as-two-handed-hafted
    name: "Tiger Fork"
    tags: [item, weapon, held, martial, two-handed, brace, monk, weapon-group/monk, weapon-group/pole-arms, weapon-group/spears, weapon-group/thrown]
    uses: 2
    settable-values: [size, uses]
    weight: 150
    cost: 1500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: tiger-fork-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 10
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: tiger-fork-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 10
            range: 20
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-tiger-fork
    name: "Weapon Proficiency (Tiger Fork)"
    short-name: "Tiger Fork"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: tiger-fork
---

# Tiger Fork

_Martial two-handed melee weapon (brace, monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x2
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 15 gp
- **Weight** 15 lb.

^stats

(_Hu Cha_): Named because it was historically used to hunt tigers, the tiger fork is a large trident with heavy tines.

A tiger fork is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-brace|brace]] weapon. A tiger fork is a special [[rangoric-srd/classes/Monk|monk]] weapon.
