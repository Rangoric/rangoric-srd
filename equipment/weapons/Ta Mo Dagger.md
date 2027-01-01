---
srd-type: "weapon"
section: "Equipment"
table-name: "Dagger, Ta Mo"
proficiency: "simple"
category: "light"
cost-gp: 6
damage-small: "1d3"
damage-medium: "1d4"
critical: "19–20/x2"
range-ft: 10
weight-lb: 2
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/light-blades, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: ta-mo-dagger
    base: breaks-as-light-blade
    name: "Ta Mo Dagger"
    tags: [item, weapon, held, simple, light-weapon, finesse, weapon-group/light-blades, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 20
    cost: 600
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: ta-mo-dagger-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 4
            threat: 2
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: ta-mo-dagger-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            threat: 2
            range: 10
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-ta-mo-dagger
    name: "Weapon Proficiency (Ta Mo Dagger)"
    short-name: "Ta Mo Dagger"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: ta-mo-dagger
---

# Ta Mo Dagger

_Simple light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** 19–20/x2
- **Type** Piercing
- **Range** 10 ft.
- **Cost** 6 gp
- **Weight** 2 lb.

^stats

Ta mo hidden daggers are two identical daggers that slot together to form an innocent-looking small baton, not more than one foot in length. The Weapon Finesse feat can be used to apply Dexterity modifiers instead of Strength to attack rolls.
