---
srd-type: "weapon"
section: "Equipment"
table-name: "Spear, jump"
proficiency: "exotic"
category: "two-handed"
cost-gp: 8
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 7
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/spears]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: jump-spear
    base: breaks-as-two-handed-hafted
    name: "Jump Spear"
    tags: [item, weapon, held, melee, weapon-group/spears, weapon-category/two-handed]
    uses: 2
    settable-values: [size, uses]
    weight: 70
    cost: 800
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: jump-spear-jump
            name: "Jump"
            tags: [exotic, two-handed]
            uses: 2
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: jump-spear-shortspear
            name: "Shortspear"
            tags: [simple, one-handed]
            uses: 1
            counts-as: shortspear
            die-count: 1
            die-sides: 6
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-jump-spear
    name: "Weapon Proficiency (Jump Spear)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: jump-spear
---

# Jump Spear

_Exotic two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Cost** 8 gp
- **Weight** 7 lb.

^stats

This weapon is a normal shortspear with a crossbar set near the tip. The wielder can set his feet on the crossbar and fall for a distance, landing on the point with the full weight of his body. This is considered a standard melee attack. If this attack hits its target, an additional 1d10 points of damage per 10 feet of falling is dealt (1d6 for small creatures, 1d12 for large). This damage is multiplied on a critical hit. Anyone who makes this type of attack takes full falling damage for the distance of the fall minus 10 feet. If the attack hits an opponent, the GM rolls an attack against the wielder's Reflex Defense with an attack bonus of the distance fallen in feet − 10, and on a miss the wielder takes half this damage. (Jumping out of a tree and missing is a painful lesson, but it must be learned.)

The jump spear is typically employed as an ambush attack. Wielders hide in trees and on low cliffs and wait for a target to walk below. If a jump spear is used in normal melee, it functions as a shortspear.
