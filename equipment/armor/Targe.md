---
srd-type: "shield"
section: "Equipment"
table-name: "Shield, targe"
category: "shield"
cost-gp: 20
armor-bonus: 1
check-penalty: -1
spell-failure: 5
weight-lb: 5
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/shield-default.png]]"
cssclasses: [srd-card, srd-shield]
cards:
  - id: targe
    base: breaks-as-light-wooden-shield
    name: "Targe"
    tags: [item, shield, arms, material/wood]
    settable-values: [size]
    spiked: 1
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - light-spiked-shield-bash
    weight: 50
    cost: 2000
    effects:
      - on: Shield
        type: base
        magnitude: 1
      - on: Armor Check Penalty
        type: shield
        magnitude: -1
---

# Targe

_Shield_

![[rangoric-art/pictures/shield-default.png|300]]

- **Shield Bonus** +1
- **Check Penalty** –1
- **Arcane Spell Failure** 5%
- **Cost** 20 gp
- **Weight** 5 lb.

^stats

The targe (tärj) is a leather-covered wooden shield, often rimmed, bound or studded with metal and including a steel spike that protrudes from the center. The shield is small enough to be worn on the back of the off-hand forearm with a weapon held in that hand (usually a dirk). It functions as a light shield with shield spikes.

As an exception to the normal rules for light shields, the targe allows a dirk held in the same hand to be used in combat. This rule does not allow an extra attack (one for the dirk and one for the targe); it simply allows the two items to be used simultaneously with increased effectiveness. The attack is treated as a shield bash that deals 1d6 points of piercing damage (as with shield spikes), but with a critical threat range of 19–20/x2 (as with a dirk). In this configuration, the dirk may not be thrown. The wielder is still subject to all modifiers for two-weapon fighting and still loses the shield’s AC bonus when using it in a bashing attack.
