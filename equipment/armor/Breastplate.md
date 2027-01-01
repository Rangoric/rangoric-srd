---
srd-type: "armor"
section: "Equipment"
table-name: "Breastplate"
category: "medium"
cost-gp: 200
armor-bonus: 5
max-dex: 3
check-penalty: -4
spell-failure: 25
speed-30: 20
speed-20: 15
weight-lb: 30
status: draft
pi-review: scanned 2026-10-15
tags: [item]
image: "[[rangoric-art/pictures/breastplate.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: breastplate
    base: breaks-as-metal-armor
    name: "Breastplate"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 25
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 300
    cost: 20000
    effects:
      - on: Armor
        type: base
        magnitude: 5
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -4
---

# Breastplate

_Medium armor_

![[rangoric-art/pictures/breastplate.png|300]]

- **Armor Bonus** +5
- **Max Dex Bonus** +3
- **Check Penalty** –4
- **Arcane Spell Failure** 25%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 200 gp
- **Weight** 30 lb.

^stats

Covering only the torso, a breastplate is made up of a single piece of sculpted metal. It comes with a helmet and greaves.
