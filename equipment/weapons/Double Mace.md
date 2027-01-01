---
srd-type: "weapon"
section: "Equipment"
table-name: "Mace, double"
proficiency: "exotic"
category: "two-handed"
cost-gp: 70
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "x2"
weight-lb: 22
damage-type: "Bludgeoning"
special: ["double"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/double, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-mace
    base: breaks-as-two-handed-hafted
    name: "Double Mace"
    tags: [item, weapon, held, exotic, two-handed, melee, double, weapon-group/double, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 220
    cost: 7000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: double-mace-first-end
            name: "First end"
            die-count: 1
            die-sides: 8
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: double-mace-second-end
            name: "Second end"
            die-count: 1
            die-sides: 8
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-double-mace
    name: "Weapon Proficiency (Double Mace)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: double-mace
---

# Double Mace

_Exotic two-handed melee weapon (double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d8 (Small 1d6/1d6)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 70 gp
- **Weight** 22 lb.

^stats

A double mace is a large double weapon. When used as if fighting with two weapons, it incurs all the normal attack penalties associated with two weapon fighting as if it were a one-handed weapon and a light weapon. A creature using a double weapon in one hand cannot use it as a double weapon.
