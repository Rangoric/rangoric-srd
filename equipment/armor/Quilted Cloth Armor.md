---
srd-type: "armor"
section: "Equipment"
table-name: "Quilted Cloth"
aliases:
  - "Quilted Cloth"
category: "light"
cost-gp: 100
armor-bonus: 1
max-dex: 8
check-penalty: 0
spell-failure: 10
speed-30: 30
speed-20: 20
weight-lb: 15
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: quilted-cloth-armor
    base: breaks-as-cloth-armor
    name: "Quilted Cloth Armor"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 5
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 150
    cost: 10000
    effects:
      - on: Armor
        type: base
        magnitude: 1
      - on: AC
        limit: query-dexterity-modifier
        to: 8
---

# Quilted Cloth Armor

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +1
- **Max Dex Bonus** +8
- **Check Penalty** 0
- **Arcane Spell Failure** 10%
- **Speed** Not reduced
- **Cost** 100 gp
- **Weight** 15 lb.

^stats

This enhanced form of padded armor has internal layers specifically designed to trap arrows, bolts, darts, shuriken, thrown daggers, and other small ranged piercing weapons. When these kinds of weapons strike you, they tend to become snagged in these layers and fail to harm you. Wearing quilted cloth armor gives you DR 3/— against attacks of this kind. The special layers of the armor have no effect on other kinds of weapons.
