---
srd-type: "armor"
section: "Equipment"
table-name: "Cleric's vest"
category: "light"
cost-gp: 10
armor-bonus: 1
max-dex: 8
check-penalty: 0
spell-failure: 10
speed-30: 30
speed-20: 20
weight-lb: 10
dr-armor-bonus: 1
damage-reduction: "none"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: clerics-vest
    base: breaks-as-leather-armor
    name: "Cleric's Vest"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 5
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 100
    cost: 1000
    effects:
      - on: Armor
        type: base
        magnitude: 1
      - on: AC
        limit: query-dexterity-modifier
        to: 8
---

# Cleric's Vest

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +1
- **Max Dex Bonus** +8
- **Check Penalty** 0
- **Arcane Spell Failure** 10%
- **Speed** Not reduced
- **Cost** 10 gp
- **Weight** 10 lb.

^stats

Cleric’s vests are crafted from bark or leather, and are designed to fit easily under robes. While not the most effective form of protection, their light weight and flexibility provide a decent cover for clerics in the field or wandering the city streets. Many cleric’s vests have a holy symbol tooled into them, identifying the wearer’s religion.
