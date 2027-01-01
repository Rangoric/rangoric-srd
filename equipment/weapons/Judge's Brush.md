---
srd-type: "weapon"
section: "Equipment"
table-name: "Brush, judge’s"
proficiency: "exotic"
category: "light"
cost-gp: 2
damage-small: "1d3"
damage-medium: "1d3"
critical: "x2"
range-ft: 10
weight-lb: 0.5
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/light-blades, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: judges-brush
    base: breaks-as-light-blade
    name: "Judge's Brush"
    tags: [item, weapon, held, exotic, light-weapon, finesse, weapon-group/light-blades, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 5
    cost: 200
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: judges-brush-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: judges-brush-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 3
            range: 10
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-judges-brush
    name: "Weapon Proficiency (Judge's Brush)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: judges-brush
---

# Judge's Brush

_Exotic light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3
- **Critical** x2
- **Type** Piercing
- **Range** 10 ft.
- **Cost** 2 gp
- **Weight** 1/2 lb.

^stats

(_Pan Guan Bi_): The judge’s brush is an all-metal, brush-shaped thrusting weapon that is normally used in pairs. The Weapon Finesse feat can be used to apply Dexterity modifiers instead of Strength to attack rolls.
