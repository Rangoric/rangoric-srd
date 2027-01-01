---
srd-type: "armor"
section: "Equipment"
table-name: "Barkskin"
category: "light"
cost-gp: 20
armor-bonus: 2
max-dex: 6
check-penalty: -1
spell-failure: 12
speed-30: 30
speed-20: 20
weight-lb: 15
dr-armor-bonus: 1
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: barkskin-armor
    base: breaks-as-wooden-armor
    name: "Barkskin Armor"
    tags: [item, armor, light-armor, material/wood]
    settable-values: [size, spiked, cost, weight]
    hit-points: 10
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 150
    cost: 2000
    effects:
      - on: Armor
        type: base
        magnitude: 2
      - on: AC
        limit: query-dexterity-modifier
        to: 6
      - on: Armor Check Penalty
        type: armor
        magnitude: -1
---

# Barkskin Armor

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +2
- **Max Dex Bonus** +6
- **Check Penalty** –1
- **Arcane Spell Failure** 12%
- **Speed** Not reduced
- **Cost** 20 gp
- **Weight** 15 lb.

^stats

This strangely thin, yet durable armor is typically made from the bark of an oak or yew tree, though armor made from other trees is not uncommon.
