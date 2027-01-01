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
image: "[[rangoric-art/pictures/shield-default.png]]"
cssclasses: [srd-card, srd-shield]
cards:
  - id: lastthrow-shield
    base: lastthrow-shield-base
    name: "Lastthrow Shield (Steel)"
    tags: [material/metal]
  - id: lastthrow-shield-wooden
    base: lastthrow-shield-base
    name: "Lastthrow Shield (Wooden)"
    tags: [material/wood]
    hardness: 5
    hit-points: 7
    counts-as: lastthrow-shield
  - id: lastthrow-shield-base # what both versions share
    base: breaks-as-light-steel-shield
    name: "Lastthrow Shield"
    tags: [item, shield, held, abstract]
    settable-values: [size, spiked, cost, weight]
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - light-shield-bash
          - light-spiked-shield-bash
          - id: lastthrow-shield-throw # thrown by a wielder proficient with shields who can wield Medium martial weapons in one hand
            name: "Lastthrow Shield (Thrown)"
            tags: [weapon, ranged, thrown]
            die-count: 1
            die-sides: 6
            range: 10
            damage-types: [slashing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
            effects:
              - on: Attack Barred # only for a wielder proficient with it (Shield Proficiency writes that)
                type: base
                magnitude: 1
                for: self
                for-query: query-weapon-not-proficient
              - on: Attack Barred # only for a wielder who can wield Medium martial weapons in one hand
                type: base
                magnitude: 1
                for: self
                for-query: query-wielder-smaller-than-medium
    weight: 40
    cost: 9500
    effects:
      - on: Shield
        type: base
        magnitude: 1
      - on: Armor Check Penalty
        type: shield
        magnitude: -1
  - id: query-wielder-smaller-than-medium # 1 for a Small or smaller character
    name: "Smaller than Medium"
    tags: [query]
    steps:
      - subtract-query: query-size-steps
      - at-least: 0
      - at-most: 1
  - id: query-weapon-shield-thrown # 1 for a thrown shield: no bash, the throw takes it off the arm
    name: "Shield Thrown"
    tags: [query]
    steps:
      - count-subject-tags: [shield, thrown]
---

# Lastthrow Shield

_Shield_

![[rangoric-art/pictures/shield-default.png|300]]

- **Shield Bonus** +1
- **Check Penalty** –1
- **Arcane Spell Failure** 15%
- **Cost** 95 gp
- **Weight** 4 lb.

^stats

In addition to benefiting from its protection, if you are proficient with a lastthrow shield you can throw it as a ranged weapon, provided you can wield Medium-sized martial weapons in one hand. The thrown shield has a range increment of 10 feet and deals 1d6 points of slashing damage with its sharpened rims. Without the velocity imparted by a throw, it deals little damage and is therefore unsuited for use as a melee weapon. (You can still make a shield bash attack, but this does not deal the additional slashing damage.) Magic lastthrow shields are handled much as armor spikes—an enhancement to the shield’s armor bonus does not affect its attack or damage rolls, nor the shield’s defensive qualities.

It is made of wood or steel, chosen when it is made or bought, but its sharpened rim is always metal. With a wooden body it still counts as a wooden shield.
