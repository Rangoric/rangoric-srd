---
srd-type: "weapon"
section: "Equipment"
table-name: "Spear"
proficiency: "simple"
category: "two-handed"
cost-gp: 2
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
range-ft: 20
weight-lb: 6
damage-type: "Piercing"
special: ["brace"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/spears, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: spear
    base: breaks-as-two-handed-hafted
    name: "Spear"
    tags: [item, weapon, held, simple, two-handed, brace, weapon-group/spears, weapon-group/thrown]
    uses: 2
    settable-values: [size, uses]
    weight: 60
    cost: 200
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: spear-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: spear-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 8
            multiplier: 3
            range: 20
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-spear
    name: "Weapon Proficiency (Spear)"
    short-name: "Spear"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: spear
---

# Spear

_Simple two-handed melee weapon (brace)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 2 gp
- **Weight** 6 lb.

^stats

A spear can be thrown. If you use a ready action to set a spear against a charge, you deal double damage on a successful hit against a charging character.
