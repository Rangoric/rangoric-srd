---
srd-type: "weapon"
section: "Equipment"
table-name: "Gauntlet, battle"
proficiency: "exotic"
category: "one-handed"
cost-gp: 25
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 5
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: battle-gauntlet # a buckler worn on the hand, which strikes with it
    base: breaks-as-buckler
    name: "Battle Gauntlet"
    tags: [item, shield, arms, buckler, weapon, weapon-group/close, material/metal]
    settable-values: [size]
    weight: 50
    cost: 2500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: battle-gauntlet-strike
            name: "Strike"
            tags: [exotic, one-handed, melee, shield-hand]
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
            effects:
              - on: Attack # the buckler arm wielding a weapon (equipment/armor/Buckler); this note waives no -1
                type: penalty
                magnitude: -1
                for: self
                for-query: query-buckler-hand-not-free
    effects: # the buckler's three, as equipment/armor/Buckler writes them
      - on: Shield
        type: base
        magnitude: 1
      - on: Armor Check Penalty
        type: shield
        magnitude: -1
      - on: Attack # the shield arm helping wield a weapon
        type: penalty
        magnitude: -1
        for-query: query-buckler-arm-attack
  - id: weapon-proficiency-battle-gauntlet
    name: "Weapon Proficiency (Battle Gauntlet)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: battle-gauntlet
---

# Battle Gauntlet

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 25 gp
- **Weight** 5 lb.

^stats

The battle gauntlet is a thick, heavy, oversized metal glove, heavily padded inside, and reinforced with large studs on the knuckles. In addition to providing a handy striking implement, adding weight and protection to the user’s blow, it is also large and sturdy enough to effectively function as a buckler (+1 Armor Bonus, –1 Armor Check Penalty, 5% Arcane Spell Failure). Someone wearing a battle gauntlet can still hold and use a weapon, but the extra weight on the arm inflicts a –1 penalty on attack rolls and negates the battle gauntlet’s use as a buckler for the rest of the round. This penalty stacks with those for fighting with an off hand weapon or two weapons, if appropriate. Opponents cannot use disarm actions to disarm wearers of a battle gauntlet. An attack with a battle gauntlet is considered an armed attack. The cost and weight given are for a single gauntlet.

This weapon uses the buckler row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
