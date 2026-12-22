---
srd-type: "weapon"
section: "Equipment"
table-name: "Aklys"
proficiency: "exotic"
category: "light"
cost-gp: 5
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
range-ft: 20
weight-lb: 2
damage-type: "Bludgeoning"
special: ["performance", "trip"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/hammers, weapon-group/thrown]
cards:
  - id: aklys
    base: breaks-as-light-hafted
    name: "Aklys"
    tags: [item, weapon, held, exotic, light-weapon, performance-weapon, trip, weapon-group/hammers, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 20
    cost: 500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: aklys-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 8
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: aklys-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 8
            range: 20
            damage-types: [bludgeoning]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-aklys
    name: "Weapon Proficiency (Aklys)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: aklys
---

# Aklys

_Exotic light melee weapon (performance, trip)._ Cost 5 gp; Dmg 1d6 (S), 1d8 (M); Critical x2; Range Increment 20 ft.; Weight 2 lb.; Type Bludgeoning. ^stats

The aklys is a hooked throwing club with a 20-foot cord; you can retrieve the aklys after throwing it as a move action. The hook allows you to make trip attacks at range. Some aklyses have holes drilled through them and whistle when flung.

An aklys is a [[rangoric-srd/equipment/Performance (Quality)|performance weapon]].
