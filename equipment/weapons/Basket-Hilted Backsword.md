---
srd-type: "weapon"
section: "Equipment"
table-name: "Backsword, basket-hilted"
proficiency: "martial"
category: "one-handed"
cost-gp: 20
damage-small: "1d4/1d3"
damage-medium: "1d6/1d4"
critical: "18–20/x2"
weight-lb: 6
damage-type: "Slashing or bludgeoning"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: basket-hilted-backsword
    base: breaks-as-one-handed-blade
    name: "Basket-Hilted Backsword"
    tags: [item, weapon, held, martial, one-handed, melee, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 60
    cost: 2000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: basket-hilted-backsword-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 6
            threat: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: basket-hilted-backsword-bludgeoning
            name: "Bludgeoning"
            die-count: 1
            die-sides: 4
            threat: 3
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-basket-hilted-backsword
    name: "Weapon Proficiency (Basket-Hilted Backsword)"
    short-name: "Basket-Hilted Backsword"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: basket-hilted-backsword
---

# Basket-Hilted Backsword

_Martial one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6/1d4 (Small 1d4/1d3)
- **Critical** 18–20/x2
- **Type** Slashing or bludgeoning
- **Cost** 20 gp
- **Weight** 6 lb.

^stats

The favorite weapon in many medieval lands is the basket-hilted backsword. This single-edged sword is around three feet in length, and the hilt features a hand guard—often elegantly crafted—that covers the top and front of the hand. Like a rapier, the guard protects the hand, but unlike a rapier’s guard, the basket hilt guard is heavy, making the weapon more suitable for slashing than thrusting. The heavy basket is a weapon in its own right. A successful attack roll with the weapon can also be resolved as a basket punch, inflicting bludgeoning damage.
