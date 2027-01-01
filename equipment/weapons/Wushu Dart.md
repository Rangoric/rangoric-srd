---
srd-type: "weapon"
section: "Equipment"
table-name: "Wushu Dart (5)"
proficiency: "martial"
category: "light"
cost-gp: 1
damage-small: "1d2"
damage-medium: "1d3"
critical: "x2"
range-ft: 10
damage-type: "Piercing"
special: ["monk"]
quantity: 5
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/close, weapon-group/monk, weapon-group/thrown, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: wushu-dart
    base: breaks-as-light-hafted
    name: "Wushu Dart"
    tags: [item, weapon, held, martial, light-weapon, monk, weapon-group/close, weapon-group/monk, weapon-group/thrown]
    settable-values: [size, uses]
    cost: 100 # for 5
    scalars:
      - id: quantity # how many are in the stack; a throw moves one to Dropped and leaves the rest in hand
        start: 5
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: wushu-dart-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: wushu-dart-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 3
            range: 10
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-wushu-dart
    name: "Weapon Proficiency (Wushu Dart)"
    short-name: "Wushu Dart"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: wushu-dart
---

# Wushu Dart

_Martial light melee weapon (monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x2
- **Type** Piercing
- **Range** 10 ft.
- **Cost** 1 gp
- **Weight** —

^stats

This sharpened wooden spike can be used as a punching weapon but it is perfectly balanced for throwing.

A wushu dart is a special [[rangoric-srd/classes/Monk|monk]] weapon.
