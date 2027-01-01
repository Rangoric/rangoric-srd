---
srd-type: "armor"
section: "Equipment"
table-name: "Full plate"
category: "heavy"
cost-gp: 1500
armor-bonus: 8
max-dex: 1
check-penalty: -6
spell-failure: 35
speed-30: 20
speed-20: 15
weight-lb: 50
status: draft
pi-review: scanned 2026-10-15
tags: [item]
image: "[[rangoric-art/pictures/full-plate.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: full-plate
    base: breaks-as-metal-armor
    name: "Full Plate"
    tags: [item, armor, heavy-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 40
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 500
    cost: 150000
    effects:
      - on: Armor
        type: base
        magnitude: 8
      - on: AC
        limit: query-dexterity-modifier
        to: 1
      - on: Armor Check Penalty
        type: armor
        magnitude: -6
---

# Full Plate

_Heavy armor_

![[rangoric-art/pictures/full-plate.png|300]]

- **Armor Bonus** +8
- **Max Dex Bonus** +1
- **Check Penalty** –6
- **Arcane Spell Failure** 35%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Run** x3
- **Cost** 1,500 gp
- **Weight** 50 lb.

^stats

The suit includes gauntlets, heavy leather boots, a visored helmet, and a thick layer of padding that is worn underneath the armor. Each suit of full plate must be individually fitted to its owner by a master armorsmith, although a captured suit can be resized to fit a new owner at a cost of 200 to 800 (2d4x100) gold pieces.
