---
srd-type: "weapon"
section: "Equipment"
table-name: "Spear, bane"
proficiency: "exotic"
category: "two-handed"
cost-gp: 50
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "x3/x2"
range-ft: 20
weight-lb: 7
damage-type: "Bludgeoning and piercing"
special: ["double"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/double, weapon-group/spears, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: bane-spear
    base: breaks-as-two-handed-hafted
    name: "Bane Spear"
    tags: [item, weapon, held, exotic, two-handed, double, weapon-group/double, weapon-group/spears, weapon-group/thrown]
    uses: 2
    settable-values: [size, uses]
    weight: 70
    cost: 5000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: bane-spear-first-end-melee
            name: "First end, melee"
            tags: [melee]
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: bane-spear-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 8
            multiplier: 3
            range: 20
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
          - id: bane-spear-second-end-melee
            name: "Second end, melee"
            tags: [melee]
            die-count: 1
            die-sides: 8
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-bane-spear
    name: "Weapon Proficiency (Bane Spear)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: bane-spear
---

# Bane Spear

_Exotic two-handed melee weapon (double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d8 (Small 1d6/1d6)
- **Critical** x3/x2
- **Type** Bludgeoning and piercing
- **Range** 20 ft.
- **Cost** 50 gp
- **Weight** 7 lb.

^stats

The bane spear is a durable shortspear, the butt end of which is set with long, solid, mace flanges that resemble an arrow’s fletching, giving the bane spear an appearance remarkably like that of a huge arrow. A bane spear is a double weapon, and can be used both to stab like a spear, and to bludgeon with the mace flanges. Fighting with a bane spear as double weapon incurs all of the normal attack penalties associated with fighting with two weapons; a one-handed weapon and a light weapon. A creature using a double weapon in one hand cannot use it as a double weapon. A bane spear may also be thrown effectively, the mace flanges/ fletching acting to stabilize and spin the spear.
