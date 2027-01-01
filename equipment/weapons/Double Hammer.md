---
srd-type: "weapon"
section: "Equipment"
table-name: "Hammer, double"
proficiency: "martial"
category: "two-handed"
cost-gp: 150
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "x3"
weight-lb: 35
damage-type: "Bludgeoning"
special: ["double"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/double, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-hammer
    base: breaks-as-two-handed-hafted
    name: "Double Hammer"
    tags: [item, weapon, held, martial, two-handed, melee, double, weapon-group/double, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 350
    cost: 15000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: double-hammer-first-end
            name: "First end"
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: double-hammer-second-end
            name: "Second end"
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-double-hammer
    name: "Weapon Proficiency (Double Hammer)"
    short-name: "Double Hammer"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: double-hammer
---

# Double Hammer

_Martial two-handed melee weapon (double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d8 (Small 1d6/1d6)
- **Critical** x3
- **Type** Bludgeoning
- **Cost** 150 gp
- **Weight** 35 lb.

^stats

As with other double weapons, the double hammer allows you to fight with it as if fighting with two weapons. If you do, you incur all of the normal attack penalties associated with fighting with two weapons, as if you were using a one-handed weapon and a light weapon. A creature using a double weapon in one hand, such as an ogre using a double hammer, cannot use it as a double weapon.
