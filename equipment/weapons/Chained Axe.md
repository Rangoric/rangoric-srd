---
srd-type: "weapon"
section: "Equipment"
table-name: "Axe, chained"
proficiency: "exotic"
category: "two-handed"
cost-gp: 15
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 15
damage-type: "Slashing"
special: ["trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: chained-axe
    base: breaks-as-two-handed-hafted
    name: "Chained Axe"
    tags: [item, weapon, held, exotic, two-handed, melee, trip, disarm, weapon-group/axes, weapon-group/flails]
    uses: 2
    settable-values: [size, uses]
    weight: 150
    cost: 1500
    die-count: 1
    die-sides: 8
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-chained-axe
    name: "Weapon Proficiency (Chained Axe)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: chained-axe
---

# Chained Axe

_Exotic two-handed melee weapon (trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Slashing
- **Cost** 15 gp
- **Weight** 15 lb.

^stats

The chained axe is a double-bladed axe-head attached to a haft by a length of chain. Similar to the flail, this weapon requires more precision to strike with the edges of the axe. Wielders get a +2 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm an enemy.

This weapon can also be used to make trip attacks. If tripped during their own trip attempt, characters can drop the chained axe to negate being tripped themselves.
