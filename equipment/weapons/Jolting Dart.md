---
srd-type: "weapon"
section: "Equipment"
table-name: "Jolting dart"
proficiency: "martial"
category: "ranged"
cost-gp: 100
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
range-ft: 20
weight-lb: 0.5
damage-type: "Piercing"
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: jolting-dart
    base: breaks-as-light-hafted
    name: "Jolting Dart"
    tags: [item, weapon, held, martial, ranged, thrown, destroyed-when-thrown, weapon-group/thrown] # once thrown, the dart is destroyed
    settable-values: [size]
    weight: 5
    cost: 10000
    die-count: 1
    die-sides: 4
    range: 20
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Damage # a creature struck takes 1d6 electricity damage too
        type: untyped
        die-count: 1
        die-sides: 6
        damage-types: [electricity]
        for: self
      - on: Proficient # anyone proficient in darts can use a jolting dart: with all simple weapons
        type: base
        magnitude: 1
        for: jolting-dart
        conditional-when-card: simple-weapon-proficiency
      - on: Proficient # or with the dart alone
        type: base
        magnitude: 1
        for: jolting-dart
        conditional-when-card: weapon-proficiency-dart
  - id: weapon-proficiency-jolting-dart
    name: "Weapon Proficiency (Jolting Dart)"
    short-name: "Jolting Dart"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: jolting-dart
---

# Jolting Dart

_Martial ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 100 gp
- **Weight** 1/2 lb.

^stats

This alchemically grown crystal dart builds up an electrical charge when thrown. A creature struck by the dart takes normal piercing damage and 1d6 points of electricity damage. Anyone proficient in [[rangoric-srd/equipment/weapons/Dart|darts]] can use a jolting dart. Once thrown, the dart is destroyed.

This weapon uses the light hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
