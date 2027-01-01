---
srd-type: "weapon"
section: "Equipment"
table-name: "Dragon whisker fork"
proficiency: "martial"
category: "two-handed"
cost-gp: 20
damage-small: "2d3"
damage-medium: "2d4"
critical: "x2"
range-ft: 20
weight-lb: 7
damage-type: "Piercing"
special: ["trip"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/pole-arms, weapon-group/spears, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dragon-whisker-fork
    base: breaks-as-two-handed-hafted
    name: "Dragon Whisker Fork"
    tags: [item, weapon, held, martial, two-handed, trip, weapon-group/pole-arms, weapon-group/spears, weapon-group/thrown]
    uses: 2
    settable-values: [size, uses]
    weight: 70
    cost: 2000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: dragon-whisker-fork-melee
            name: "Melee"
            tags: [melee]
            die-count: 2
            die-sides: 4
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: dragon-whisker-fork-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 2
            die-sides: 4
            range: 20
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dragon-whisker-fork
    name: "Weapon Proficiency (Dragon Whisker Fork)"
    short-name: "Dragon Whisker Fork"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: dragon-whisker-fork
---

# Dragon Whisker Fork

_Martial two-handed melee weapon (trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d4 (Small 2d3)
- **Critical** x2
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 20 gp
- **Weight** 7 lb.

^stats

(_Long Xu Cho_): A slender, two-handed trident, the dragon whisker fork’s two side tines are wavy and extend horizontally from the weapon, while the central tine is typically wide and flat.
