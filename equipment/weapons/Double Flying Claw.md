---
srd-type: "weapon"
section: "Equipment"
table-name: "Claw, double flying"
proficiency: "exotic"
category: "one-handed"
cost-gp: 18
damage-small: "1d8"
damage-medium: "1d10"
critical: "x2"
weight-lb: 4
damage-type: "Slashing"
special: ["disarm", "trip"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-flying-claw
    base: breaks-as-rope-weapon
    name: "Double Flying Claw"
    tags: [item, weapon, held, exotic, one-handed, melee, disarm, trip, double, weapon-group/flails]
    settable-values: [size, uses]
    weight: 40
    cost: 1800
    die-count: 1
    die-sides: 10
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-double-flying-claw
    name: "Weapon Proficiency (Double Flying Claw)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: double-flying-claw
---

# Double Flying Claw

_Exotic one-handed melee weapon (disarm, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x2
- **Type** Slashing
- **Cost** 18 gp
- **Weight** 4 lb.

^stats

(_Shuang Fei Zhua_): The double flying claw consists of two metal claws—the five hooks on each spread like a clawing hand—connected by a doubled cord six feet or more in length. A double flying claw is a double weapon. When used as a double weapon, it incurs all of the normal attack penalties associated with fighting with two weapons (although the off-hand weapon is considered light). The wielder can make trip attacks with a double flying claw, and if he is tripped during the trip attempt, he can drop the weapon to avoid being tripped himself. A double flying claw can also be used to disarm an opponent, adding a +2 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm.

This weapon counts as made of rope for [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
