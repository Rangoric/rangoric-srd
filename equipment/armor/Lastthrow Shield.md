---
srd-type: "shield"
section: "Equipment"
table-name: "Shield, lastthrow"
category: "shield"
cost-gp: 95
armor-bonus: 1
check-penalty: -1
spell-failure: 15
weight-lb: 4
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: lastthrow-shield
    tags: [item, shield, held]
    settable-values: [size, spiked, cost, weight]
    decks:
      - id: attacks
        name: Attacks
        cards:
          - light-shield-bash
          - light-spiked-shield-bash
    weight: 40
    cost: 9500
    effects:
      - on: Shield
        type: base
        magnitude: 1
      - on: Armor Check Penalty
        type: shield
        magnitude: -1
---

# Lastthrow Shield

_Shield._ Cost 95 gp; Shield Bonus +1; Armor Check Penalty –1; Arcane Spell Failure 15%; Weight 4 lb. ^stats

In addition to benefiting from its protection, if you are proficient with a lastthrow shield you can throw it as a ranged weapon, provided you can wield Medium-sized martial weapons in one hand. The thrown shield has a range increment of 10 feet and deals 1d6 points of slashing damage with its sharpened rims. Without the velocity imparted by a throw, it deals little damage and is therefore unsuited for use as a melee weapon. (You can still make a shield bash attack, but this does not deal the additional slashing damage.) Magic lastthrow shields are handled much as armor spikes—an enhancement to the shield’s armor bonus does not affect its attack or damage rolls, nor the shield’s defensive qualities.
