---
srd-type: "armor"
section: "Equipment"
table-name: "Padded"
category: "light"
cost-gp: 5
armor-bonus: 1
max-dex: 8
check-penalty: 0
spell-failure: 5
speed-30: 30
speed-20: 20
weight-lb: 10
status: draft
pi-review: scanned 2026-10-15
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: padded-armor
    base: breaks-as-cloth-armor
    name: "Padded Armor"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 5
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 100
    cost: 500
    effects:
      - on: Armor
        type: base
        magnitude: 1
      - on: AC
        limit: query-dexterity-modifier
        to: 8
---

# Padded Armor

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +1
- **Max Dex Bonus** +8
- **Check Penalty** 0
- **Arcane Spell Failure** 5%
- **Speed** Not reduced
- **Cost** 5 gp
- **Weight** 10 lb.

^stats
