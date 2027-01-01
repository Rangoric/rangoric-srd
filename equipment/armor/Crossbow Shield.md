---
srd-type: "shield"
section: "Equipment"
table-name: "Shield, crossbow"
category: "shield"
cost-gp: 85
armor-bonus: 2
check-penalty: -1
spell-failure: 15
weight-lb: 6
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/shield-default.png]]"
cssclasses: [srd-card, srd-shield]
cards:
  - id: crossbow-shield
    base: breaks-as-light-wooden-shield
    name: "Crossbow Shield"
    tags: [item, shield, held, material/wood]
    settable-values: [size, spiked, cost, weight]
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - light-shield-bash
          - light-spiked-shield-bash
    weight: 60
    cost: 8500
    effects:
      - on: Shield
        type: base
        magnitude: 2
      - on: Armor Check Penalty
        type: shield
        magnitude: -1
---

# Crossbow Shield

_Shield_

![[rangoric-art/pictures/shield-default.png|300]]

- **Shield Bonus** +2
- **Check Penalty** –1
- **Arcane Spell Failure** 15%
- **Cost** 85 gp
- **Weight** 6 lb.

^stats

This is a rectangular wooden shield mounted on front of a crossbow. It provides protection only on rounds when you hold the crossbow at the ready (making an attack with it or readying an action to do so). The shield does not interfere with the normal function of the crossbow.
