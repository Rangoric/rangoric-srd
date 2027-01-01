---
srd-type: "weapon"
section: "Equipment"
table-name: "Chain, balled"
proficiency: "exotic"
category: "two-handed"
cost-gp: 20
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "x2"
weight-lb: 18
damage-type: "Bludgeoning and piercing"
special: ["double", "trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/double, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: balled-chain
    base: breaks-as-two-handed-metal-hafted
    name: "Balled Chain"
    tags: [item, weapon, held, exotic, two-handed, melee, finesse, reach, reach-adjacent, double, trip, disarm, weapon-group/double, weapon-group/flails]
    uses: 2
    settable-values: [size, uses]
    weight: 180
    cost: 2000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: balled-chain-first-end
            name: "First end"
            die-count: 1
            die-sides: 8
            damage-types: [bludgeoning, piercing]
            reach: 10
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: balled-chain-second-end
            name: "Second end"
            die-count: 1
            die-sides: 8
            damage-types: [bludgeoning, piercing]
            reach: 10
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-balled-chain
    name: "Weapon Proficiency (Balled Chain)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: balled-chain
---

# Balled Chain

_Exotic two-handed melee weapon (double, trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d8 (Small 1d6/1d6)
- **Critical** x2
- **Type** Bludgeoning and piercing
- **Cost** 20 gp
- **Weight** 18 lb.

^stats

Similar to a spiked chain, a balled chain has a large morning star head attached to each end. A balled chain has reach and can strike at opponents 10 feet away. In addition, unlike many other weapons with reach, the balled chain can be used against adjacent foes.

Balled chains may be used as double weapons, but doing so limits their reach to five feet and incurs all the normal attack penalties associated with fighting with two weapons, as if the wielder were using a one-handed weapon and a light weapon.

Because the chain can wrap around an enemy’s leg or other limb, it can make trip attacks. If tripped during his trip attempt, the wielder can drop the chain to avoid being tripped.

The balled chain provides a +2 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm an opponent.

The Weapon Finesse feat may be used to apply Dexterity modifiers instead of Strength modifiers to attack rolls with a balled chain.

This weapon uses the two-handed metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
