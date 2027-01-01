---
srd-type: "weapon"
section: "Equipment"
table-name: "Chain, scarf"
proficiency: "exotic"
category: "one-handed"
cost-gp: 10
damage-small: "1d4/1d4"
damage-medium: "1d4/1d4"
critical: "x3"
weight-lb: 1
damage-type: "Slashing"
special: ["trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: scarf-chain
    base: breaks-as-one-handed-metal-hafted
    name: "Scarf Chain"
    tags: [item, weapon, held, exotic, one-handed, melee, trip, disarm, weapon-group/flails]
    settable-values: [size, uses]
    weight: 10
    cost: 1000
    die-count: 1
    die-sides: 4
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-scarf-chain
    name: "Weapon Proficiency (Scarf Chain)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: scarf-chain
---

# Scarf Chain

_Exotic one-handed melee weapon (trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4/1d4
- **Critical** x3
- **Type** Slashing
- **Cost** 10 gp
- **Weight** 1 lb.

^stats

A scarf chain is a thin weighted chain sewn into a silk scarf (included in the price). It can be used like a spiked chain, and can be used as a garrote by wrapping it about an opponent’s neck. The scarf chain is an easily concealable weapon, as it simply appears to be an ordinary silk scarf.

Upon making and maintaining a successful grapple attack with a scarf chain, follow the normal rules for suffocation. Creatures grappled with this weapon are not able to speak or shout (and casting spells requiring verbal components is impossible). Also, while grappled by a scarf chain, a character takes the full weapon damage each round.

A scarf chain can also be used to make trip and disarm attacks, giving its wielder a +1 bonus on those [[rangoric-srd/combat/Combat Maneuvers|combat maneuver checks]].

The [[rangoric-srd/equipment/gear/Reinforced Scarf|reinforced scarf]] is a different item: a scarf reinforced with chain links that can be used like a length of chain.

This weapon uses the one-handed metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
