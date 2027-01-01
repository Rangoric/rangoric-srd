---
srd-type: "weapon"
section: "Equipment"
table-name: "Hammer, light"
proficiency: "martial"
category: "light"
cost-gp: 1
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
range-ft: 20
weight-lb: 2
damage-type: "Bludgeoning"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/hammers, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: light-hammer
    base: breaks-as-light-hafted
    name: "Light Hammer"
    tags: [item, weapon, held, martial, light-weapon, weapon-group/hammers, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 20
    cost: 100
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: light-hammer-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 4
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: light-hammer-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            range: 20
            damage-types: [bludgeoning]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-light-hammer
    name: "Weapon Proficiency (Light Hammer)"
    short-name: "Light Hammer"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: light-hammer
---

# Light Hammer

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Bludgeoning
- **Range** 20 ft.
- **Cost** 1 gp
- **Weight** 2 lb.

^stats

A lighter version of a warhammer, this weapon usually has a sleek metal head with one striking surface.
