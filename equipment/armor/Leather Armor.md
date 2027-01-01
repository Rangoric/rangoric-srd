---
srd-type: "armor"
section: "Equipment"
table-name: "Leather"
category: "light"
cost-gp: 10
armor-bonus: 2
max-dex: 6
check-penalty: 0
spell-failure: 10
speed-30: 30
speed-20: 20
weight-lb: 15
status: draft
pi-review: scanned 2026-10-15
tags: [item]
image: "[[rangoric-art/pictures/leather-armor.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: leather-armor
    base: breaks-as-leather-armor
    name: "Leather Armor"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 10
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 150
    cost: 1000
    effects:
      - on: Armor
        type: base
        magnitude: 2
      - on: AC
        limit: query-dexterity-modifier
        to: 6
---

# Leather Armor

_Light armor_

![[rangoric-art/pictures/leather-armor.png|300]]

- **Armor Bonus** +2
- **Max Dex Bonus** +6
- **Check Penalty** 0
- **Arcane Spell Failure** 10%
- **Speed** Not reduced
- **Cost** 10 gp
- **Weight** 15 lb.

^stats
