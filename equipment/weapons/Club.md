---
srd-type: "weapon"
section: "Equipment"
table-name: "Club"
proficiency: "simple"
category: "one-handed"
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
range-ft: 10
weight-lb: 3
damage-type: "Bludgeoning"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/hammers, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: club
    base: breaks-as-one-handed-hafted
    name: "Club"
    tags: [item, weapon, held, simple, one-handed, weapon-group/hammers, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 30
    cost: 0
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: club-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: club-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 6
            range: 10
            damage-types: [bludgeoning]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-club
    name: "Weapon Proficiency (Club)"
    short-name: "Club"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: club
---

# Club

_Simple one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Range** 10 ft.
- **Cost** —
- **Weight** 3 lb.

^stats

This weapon is usually just a shaped piece of wood, sometimes with a few nails or studs embedded in it.
