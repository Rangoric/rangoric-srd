---
srd-type: "weapon"
section: "Equipment"
table-name: "Staff, telescopic"
proficiency: "simple"
category: "two-handed"
cost-gp: 85
damage-small: "1d4/1d4"
damage-medium: "1d6/1d6"
critical: "x2"
weight-lb: 5
damage-type: "Bludgeoning"
special: ["double"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/double, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: telescopic-staff
    base: breaks-as-two-handed-metal-hafted
    name: "Telescopic Staff"
    tags: [item, weapon, held, simple, two-handed, melee, double, weapon-group/double, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 50
    cost: 8500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: telescopic-staff-first-end
            name: "First end"
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: telescopic-staff-second-end
            name: "Second end"
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-telescopic-staff
    name: "Weapon Proficiency (Telescopic Staff)"
    short-name: "Telescopic Staff"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: telescopic-staff
---

# Telescopic Staff

_Simple two-handed melee weapon (double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6/1d6 (Small 1d4/1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 85 gp
- **Weight** 5 lb.

^stats

Resembling nothing more than a foot-long iron tube when retracted, the telescopic staff is a popular innovation that is often disguised as a scroll tube. With the touch of a button, it instantly telescopes out at both ends to form a six-foot staff of tubular iron. Pressing the button again causes the internal spring mechanism to retract the staff. A telescopic staff is a double weapon that incurs all of the normal attack penalties associated with fighting with a one-handed weapon and a light weapon. A creature using a double weapon in one hand, such as an ogre using a telescopic staff, cannot use it as a double weapon.

This weapon uses the two-handed metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
