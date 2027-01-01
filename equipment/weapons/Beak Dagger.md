---
srd-type: "weapon"
section: "Equipment"
table-name: "Dagger, beak"
proficiency: "simple"
category: "light"
cost-gp: 40
damage-small: "1d3+1"
damage-medium: "1d4+1"
critical: "19–20/x2"
range-ft: 10
weight-lb: 1
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: beak-dagger
    base: breaks-as-light-blade
    name: "Beak Dagger"
    tags: [item, weapon, held, simple, light-weapon, weapon-group/light-blades, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 10
    cost: 4000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: beak-dagger-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 4
            threat: 2
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: beak-dagger-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            threat: 2
            range: 10
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
    effects:
      - on: Damage
        type: untyped
        magnitude: 1
        for: self
  - id: weapon-proficiency-beak-dagger
    name: "Weapon Proficiency (Beak Dagger)"
    short-name: "Beak Dagger"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: beak-dagger
---

# Beak Dagger

_Simple light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4+1 (Small 1d3+1)
- **Critical** 19–20/x2
- **Type** Piercing
- **Range** 10 ft.
- **Cost** 40 gp
- **Weight** 1 lb.

^stats

This small knife is made from the beak of a [[rangoric-srd/monsters/Carvet|carvet]]. Strong as normal iron, this blade is razor sharp. Primitive cultures and barbarians often employ this type of weapon.
