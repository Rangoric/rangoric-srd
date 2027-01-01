---
srd-type: "weapon"
section: "Equipment"
table-name: "Chain, spiked"
proficiency: "exotic"
category: "two-handed"
cost-gp: 25
damage-small: "1d6"
damage-medium: "2d4"
critical: "x2"
weight-lb: 10
damage-type: "Piercing"
special: ["reach", "disarm", "trip"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: spiked-chain
    base: breaks-as-two-handed-metal-hafted
    name: "Spiked Chain"
    tags: [item, weapon, held, exotic, two-handed, melee, finesse, reach, reach-adjacent, disarm, trip, weapon-group/flails]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 2500
    die-count: 2
    die-sides: 4
    reach: 10
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-spiked-chain
    name: "Weapon Proficiency (Spiked Chain)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: spiked-chain
---

# Spiked Chain

_Exotic two-handed melee weapon (reach, disarm, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d4 (Small 1d6)
- **Critical** x2
- **Type** Piercing
- **Cost** 25 gp
- **Weight** 10 lb.

^stats

A spiked chain is about 4 feet in length and covered in wicked barbs. Some have metal hoops to use as handgrips. A spiked chain has reach, so you can strike opponents 10 feet away with it. In addition, unlike most other weapons with reach, it can be used against an adjacent foe.

You can make trip attacks with the chain. If you are tripped during your own trip attempt, you can drop the chain to avoid being tripped.

When using a spiked chain, you get a +2 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm an opponent.

You can use the Weapon Finesse feat to apply your Dexterity modifier instead of your Strength modifier to attack rolls with a spiked chain sized for you, even though it isn’t a light weapon for you.

This weapon uses the two-handed metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
