---
srd-type: "shield"
section: "Equipment"
table-name: "Shield, light wooden quickdraw"
category: "shield"
cost-gp: 53
armor-bonus: 1
check-penalty: -2
spell-failure: 5
weight-lb: 6
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/light-wooden-shield.png]]"
cssclasses: [srd-card, srd-shield]
cards:
  - id: light-wooden-quickdraw-shield
    base: breaks-as-light-wooden-shield
    name: "Light Wooden Quickdraw Shield"
    tags: [item, shield, held, material/wood]
    settable-values: [size, spiked, cost, weight]
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - light-shield-bash
          - light-spiked-shield-bash
    weight: 60
    cost: 5300
    effects:
      - on: Shield
        type: base
        magnitude: 1
      - on: Armor Check Penalty
        type: shield
        magnitude: -2
---

# Light Wooden Quickdraw Shield

_Shield_

![[rangoric-art/pictures/light-wooden-shield.png|300]]

- **Shield Bonus** +1
- **Check Penalty** –2
- **Arcane Spell Failure** 5%
- **Cost** 53 gp
- **Weight** 6 lb.

^stats

A wooden quickdraw shield is essentially the same as a steel quickdraw shield, except it responds differently to some spells and effects (such as _[[rangoric-srd/spells/Rusting Grasp|rusting grasp]]_). A druid can use a light wooden quickdraw shield, but not a steel quickdraw shield.
