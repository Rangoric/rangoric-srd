---
srd-type: "weapon"
section: "Equipment"
table-name: "Shortspear"
proficiency: "simple"
category: "one-handed"
cost-gp: 1
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
range-ft: 20
weight-lb: 3
damage-type: "Piercing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/spears, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: shortspear
    base: breaks-as-one-handed-hafted
    name: "Shortspear"
    tags: [item, weapon, held, simple, one-handed, weapon-group/spears, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 30
    cost: 100
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: shortspear-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 6
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: shortspear-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 6
            range: 20
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-shortspear
    name: "Weapon Proficiency (Shortspear)"
    short-name: "Shortspear"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: shortspear
---

# Shortspear

_Simple one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 1 gp
- **Weight** 3 lb.

^stats

A shortspear is about 3 feet in length, making it a suitable thrown weapon. A shortspear is small enough to wield one-handed. It may also be thrown.
