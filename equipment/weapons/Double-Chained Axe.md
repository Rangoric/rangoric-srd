---
srd-type: "weapon"
section: "Equipment"
table-name: "Axe, double-chained"
proficiency: "exotic"
category: "two-handed"
cost-gp: 30
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "x3"
weight-lb: 20
damage-type: "Slashing"
special: ["trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-chained-axe
    base: breaks-as-two-handed-hafted
    name: "Double-Chained Axe"
    tags: [item, weapon, held, exotic, two-handed, melee, trip, disarm, double, weapon-group/axes, weapon-group/flails]
    uses: 2
    settable-values: [size, uses]
    weight: 200
    cost: 3000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: double-chained-axe-first-end
            name: "First end"
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: double-chained-axe-second-end
            name: "Second end"
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-double-chained-axe
    name: "Weapon Proficiency (Double-Chained Axe)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: double-chained-axe
---

# Double-Chained Axe

_Exotic two-handed melee weapon (trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d8 (Small 1d6/1d6)
- **Critical** x3
- **Type** Slashing
- **Cost** 30 gp
- **Weight** 20 lb.

^stats

The double-chained axe is a long haft with a chain axe attached to either end. It may be used as a double weapon, but the user incurs all the normal attack penalties for fighting with two weapons, as if he were using a one-handed weapon and a light weapon. The double-chained axe may not be used as a double weapon if wielded in one hand.

This axe provides a +2 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm an enemy.

This weapon can make trip attacks. If tripped during a trip attempt, the wielder can drop the chained axe to avoid being tripped themselves.
