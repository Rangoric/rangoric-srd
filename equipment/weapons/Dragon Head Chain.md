---
srd-type: "weapon"
section: "Equipment"
table-name: "Chain, dragon head"
proficiency: "exotic"
category: "two-handed"
cost-gp: 10
damage-small: "1d4/1d4"
damage-medium: "1d4/1d4"
critical: "x2"
weight-lb: 3
damage-type: "Bludgeoning or piercing"
special: ["trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dragon-head-chain
    base: breaks-as-two-handed-metal-hafted
    name: "Dragon Head Chain"
    tags: [item, weapon, held, exotic, two-handed, melee, finesse, trip, disarm, double, weapon-group/flails]
    uses: 2
    settable-values: [size, uses]
    weight: 30
    cost: 1000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: dragon-head-chain-first-end
            name: "First end"
            die-count: 1
            die-sides: 4
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: dragon-head-chain-second-end
            name: "Second end"
            die-count: 1
            die-sides: 4
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dragon-head-chain
    name: "Weapon Proficiency (Dragon Head Chain)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: dragon-head-chain
---

# Dragon Head Chain

_Exotic two-handed melee weapon (trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4/1d4
- **Critical** x2
- **Type** Bludgeoning or piercing
- **Cost** 10 gp
- **Weight** 3 lb.

^stats

(_Long Tao Gun Ban_): A rare weapon, the dragon head stick is not a stick at all, but is a six-foot length of thin chain with a metal weight shaped like a dragon’s head at one end and a barbed metal dart at the other. A dragon head stick is a double weapon, and if used as such, it incurs all of the normal attack penalties associated with fighting with two weapons (although the off-hand weapon is considered light). A dragon head stick can also be used to make trip attacks. If the wielder is tripped during her trip attempt, she can drop the weapon to avoid being tripped herself. The Weapon Finesse feat can be applied to add Dexterity modifiers instead of Strength modifiers to attack rolls with a dragon head stick. A dragon head stick can also be used to disarm an opponent, adding a +2 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm.

This weapon uses the two-handed metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
