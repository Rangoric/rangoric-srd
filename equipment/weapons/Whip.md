---
srd-type: "weapon"
section: "Equipment"
table-name: "Whip"
proficiency: "exotic"
category: "one-handed"
cost-gp: 1
damage-small: "1d2"
damage-medium: "1d3"
critical: "x2"
weight-lb: 2
damage-type: "Slashing"
special: ["reach", "nonlethal", "disarm", "trip"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: whip
    base: breaks-as-leather-weapon
    name: "Whip"
    tags: [item, weapon, held, exotic, one-handed, melee, finesse, reach, reach-adjacent, nonlethal, disarm, trip, no-attacks-of-opportunity, whip, weapon-group/flails]
    settable-values: [size, uses]
    weight: 20
    cost: 100
    die-count: 1
    die-sides: 3
    reach: 15
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-whip
    name: "Weapon Proficiency (Whip)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: whip
---

# Whip

_Exotic one-handed melee weapon (reach, nonlethal, disarm, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x2
- **Type** Slashing
- **Cost** 1 gp
- **Weight** 2 lb.

^stats

A whip deals nonlethal damage. It deals no damage to any creature with an armor bonus of +1 or higher or a natural armor bonus of +3 or higher. The whip is treated as a melee weapon with 15-foot reach, though you don’t threaten the area into which you can make an attack. In addition, unlike most other weapons with reach, you can use it against foes anywhere within your reach (including adjacent foes).

Using a whip provokes an attack of opportunity, just as if you had used a ranged weapon.

You can make trip attacks with a whip. If you are tripped during your own trip attempt, you can drop the whip to avoid being tripped.

When using a whip, you get a +2 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm an opponent.

You can use the Weapon Finesse feat to apply your Dexterity modifier instead of your Strength modifier to attack rolls with a whip sized for you, even though it isn’t a light weapon for you.

A whip is made of leather.
