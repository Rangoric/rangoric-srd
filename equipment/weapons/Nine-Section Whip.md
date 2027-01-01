---
srd-type: "weapon"
section: "Equipment"
table-name: "Nine-Section Whip"
proficiency: "exotic"
category: "one-handed"
cost-gp: 8
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
weight-lb: 3
damage-type: "Bludgeoning"
special: ["blocking", "distracting", "monk", "trip"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/flails, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: nine-section-whip
    base: breaks-as-one-handed-metal-hafted
    name: "Nine-Section Whip"
    tags: [item, weapon, held, exotic, melee, blocking, distracting, monk, trip, weapon-group/flails, weapon-group/monk, weapon-category/one-handed]
    settable-values: [size, uses]
    weight: 30
    cost: 800
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: nine-section-whip-one-handed
            name: "One-handed"
            tags: [one-handed]
            uses: 1
            die-count: 1
            die-sides: 8
            threat: 2
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: nine-section-whip-two-handed
            name: "Two-handed"
            tags: [two-handed]
            uses: 2
            die-count: 1
            die-sides: 8
            threat: 2
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-nine-section-whip
    name: "Weapon Proficiency (Nine-Section Whip)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: nine-section-whip
---

# Nine-Section Whip

_Exotic one-handed melee weapon (blocking, distracting, monk, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x2
- **Type** Bludgeoning
- **Cost** 8 gp
- **Weight** 3 lb.

^stats

The nine-section whip consists of steel bars linked together. The final bar is a 6-inch weighted spike. This weapon can be wielded as a single-handed weapon, a two-handed weapon, or in pairs.

A nine-section whip is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-blocking|blocking]] weapon. A nine-section whip is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-distracting|distracting]] weapon. You can make [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] attacks with a nine-section whip. If you are tripped during your own trip attempt, you can drop it to avoid being tripped. A nine-section whip is a special [[rangoric-srd/classes/Monk|monk]] weapon.

This weapon uses the one-handed metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
