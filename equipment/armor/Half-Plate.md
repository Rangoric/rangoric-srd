---
srd-type: "armor"
section: "Equipment"
table-name: "Half-plate"
category: "heavy"
cost-gp: 600
armor-bonus: 7
max-dex: 0
check-penalty: -7
spell-failure: 40
speed-30: 20
speed-20: 15
weight-lb: 50
status: draft
pi-review: scanned 2026-10-15
tags: [item]
image: "[[rangoric-art/pictures/half-plate.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: half-plate
    base: breaks-as-metal-armor
    name: "Half-Plate"
    tags: [item, armor, heavy-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 35
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 500
    cost: 60000
    effects:
      - on: Armor
        type: base
        magnitude: 7
      - on: AC
        limit: query-dexterity-modifier
        to: 0
      - on: Armor Check Penalty
        type: armor
        magnitude: -7
---

# Half-Plate

_Heavy armor_

![[rangoric-art/pictures/half-plate.png|300]]

- **Armor Bonus** +7
- **Max Dex Bonus** 0
- **Check Penalty** –7
- **Arcane Spell Failure** 40%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Run** x3
- **Cost** 600 gp
- **Weight** 50 lb.

^stats

The suit includes gauntlets.
