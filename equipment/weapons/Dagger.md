---
srd-type: "weapon"
section: "Equipment"
table-name: "Dagger"
proficiency: "simple"
category: "light"
cost-gp: 2
damage-small: "1d3"
damage-medium: "1d4"
critical: "19–20/x2"
range-ft: 10
weight-lb: 1
damage-type: "Piercing or slashing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/light-blades, weapon-group/thrown]
image: "[[rangoric-art/pictures/dagger.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dagger
    base: breaks-as-light-blade
    name: "Dagger"
    tags: [item, weapon, held, simple, light-weapon, weapon-group/light-blades, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 10
    cost: 200
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: dagger-melee-piercing
            name: "Melee, piercing"
            tags: [melee]
            die-count: 1
            die-sides: 4
            threat: 2
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: dagger-melee-slashing
            name: "Melee, slashing"
            tags: [melee]
            die-count: 1
            die-sides: 4
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: dagger-thrown-piercing
            name: "Thrown, piercing"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            threat: 2
            range: 10
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
          - id: dagger-thrown-slashing
            name: "Thrown, slashing"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            threat: 2
            range: 10
            damage-types: [slashing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dagger
    name: "Weapon Proficiency (Dagger)"
    short-name: "Dagger"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: dagger
---

# Dagger

_Simple light melee weapon_

![[rangoric-art/pictures/dagger.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** 19–20/x2
- **Type** Piercing or slashing
- **Range** 10 ft.
- **Cost** 2 gp
- **Weight** 1 lb.

^stats

A dagger has a blade that is about 1 foot in length. You get a +2 bonus on Sleight of Hand checks made to conceal a dagger on your body (see the Sleight of Hand skill).
