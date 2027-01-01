---
srd-type: "weapon"
section: "Equipment"
table-name: "Kama, double-chained"
aliases:
  - "Kama, Double-Chained"
proficiency: "exotic"
category: "two-handed"
cost-gp: 8
damage-small: "1d4/1d4"
damage-medium: "1d6/1d6"
critical: "x2"
weight-lb: 4
damage-type: "Slashing"
special: ["double", "monk", "reach", "trip", "disarm"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/double, weapon-group/flails, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-chained-kama
    base: breaks-as-two-handed-hafted
    name: "Double-Chained Kama"
    tags: [item, weapon, held, exotic, two-handed, melee, double, monk, reach, trip, disarm, weapon-group/double, weapon-group/flails, weapon-group/monk]
    uses: 2
    settable-values: [size, uses]
    weight: 40
    cost: 800
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: double-chained-kama-first-end
            name: "First end"
            die-count: 1
            die-sides: 6
            reach: 10
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: double-chained-kama-second-end
            name: "Second end"
            die-count: 1
            die-sides: 6
            reach: 10
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-double-chained-kama
    name: "Weapon Proficiency (Double-Chained Kama)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: double-chained-kama
---

# Double-Chained Kama

_Exotic two-handed melee weapon (double, monk, reach, trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6/1d6 (Small 1d4/1d4)
- **Critical** x2
- **Type** Slashing
- **Cost** 8 gp
- **Weight** 4 lb.

^stats

This weapon comprises a pair of [[rangoric-srd/equipment/weapons/Kama|kama]] connected with an 8-foot length of chain. The wielder can attack as if armed with a single kama in each hand or extend the chain to make a single reach attack. By swinging the chain, the wielder can whip the kama about to [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] or [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] opponents. Furthermore, if one of the weapons is dropped, the wielder can retrieve it as a free action by pulling on the chain.

A double-chained kama is a double weapon: you can fight with it as if fighting with two weapons, with all the normal attack penalties, just as if you were using a one-handed weapon and a light weapon. A creature wielding a double-chained kama in one hand can’t use it as a double weapon—only one end of the weapon can be used in any given round. When you extend the chain, a double-chained kama has reach: you can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe. You can make [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] attacks with a double-chained kama. If you are tripped during your own trip attempt, you can drop it to avoid being tripped. A double-chained kama is a special [[rangoric-srd/classes/Monk|monk]] weapon.

This weapon uses the two-handed hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
