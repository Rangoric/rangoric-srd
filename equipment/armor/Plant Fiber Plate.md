---
srd-type: "armor"
section: "Equipment"
table-name: "Plant fiber plate"
category: "heavy"
cost-gp: 500
armor-bonus: 7
max-dex: 1
check-penalty: -7
spell-failure: 40
speed-30: 20
speed-20: 15
weight-lb: 40
dr-armor-bonus: 4
damage-reduction: "3/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: plant-fiber-plate
    base: breaks-as-wooden-armor
    name: "Plant Fiber Plate"
    tags: [item, armor, heavy-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 35
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 400
    cost: 50000
    effects:
      - on: Armor
        type: base
        magnitude: 7
      - on: AC
        limit: query-dexterity-modifier
        to: 1
      - on: Armor Check Penalty
        type: armor
        magnitude: -7
---

# Plant Fiber Plate

_Heavy armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +7
- **Max Dex Bonus** +1
- **Check Penalty** –7
- **Arcane Spell Failure** 40%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Run** x3
- **Cost** 500 gp
- **Weight** 40 lb.

^stats

This heavy armor is made from densely compressed plates of extremely tough and resistant plant fibers. This armor can be enchanted through standard means.
