---
srd-type: "weapon"
section: "Equipment"
table-name: "Machete"
proficiency: "simple"
category: "one-handed"
cost-gp: 5
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
range-ft: 10
weight-lb: 2
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: machete
    base: breaks-as-one-handed-blade
    name: "Machete"
    tags: [item, weapon, held, simple, one-handed, weapon-group/light-blades, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 20
    cost: 500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: machete-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 6
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: machete-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 6
            range: 10
            damage-types: [slashing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-machete
    name: "Weapon Proficiency (Machete)"
    short-name: "Machete"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: machete
---

# Machete

_Simple one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Slashing
- **Range** 10 ft.
- **Cost** 5 gp
- **Weight** 2 lb.

^stats

Although smaller than a short sword, the machete is still an effective primary weapon for Small creatures, made all the more deadly because of its use as a ranged weapon.
