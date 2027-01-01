---
srd-type: "armor"
section: "Equipment"
table-name: "Four-Mirror"
aliases:
  - "Four-Mirror"
category: "medium"
cost-gp: 125
armor-bonus: 6
max-dex: 2
check-penalty: -5
spell-failure: 30
speed-30: 20
speed-20: 15
weight-lb: 45
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: four-mirror-armor
    base: breaks-as-metal-armor
    name: "Four-Mirror Armor"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 30
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 450
    cost: 12500
    effects:
      - on: Armor
        type: base
        magnitude: 6
      - on: AC
        limit: query-dexterity-modifier
        to: 2
      - on: Armor Check Penalty
        type: armor
        magnitude: -5
---

# Four-Mirror Armor

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +6
- **Max Dex Bonus** +2
- **Check Penalty** –5
- **Arcane Spell Failure** 30%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 125 gp
- **Weight** 45 lb.

^stats

This armor consists of four plates harnessed together with leather shoulder straps. Two round plates protect your front and back, while two smaller rectangular plates cover the sides of the torso. Four-mirror armor is worn over chainmail to provide added protection, and comes with a spiked helmet with a chainmail hood.
