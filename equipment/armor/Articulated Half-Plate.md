---
srd-type: "armor"
section: "Equipment"
table-name: "Articulated half-plate"
category: "heavy"
cost-gp: 800
armor-bonus: 7
max-dex: 1
check-penalty: -6
spell-failure: 40
speed-30: 20
speed-20: 15
weight-lb: 45
special: ["no-run-limit"]
dr-armor-bonus: 4
damage-reduction: "3/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/half-plate.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: articulated-half-plate
    base: breaks-as-metal-armor
    name: "Articulated Half-Plate"
    tags: [item, armor, heavy-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 35
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 450
    cost: 80000
    effects:
      - on: Armor
        type: base
        magnitude: 7
      - on: AC
        limit: query-dexterity-modifier
        to: 1
      - on: Armor Check Penalty
        type: armor
        magnitude: -6
      - on: Full Run In Heavy Armor
        type: base
        magnitude: 1
---

# Articulated Half-Plate

_Heavy armor_

![[rangoric-art/pictures/half-plate.png|300]]

- **Armor Bonus** +7
- **Max Dex Bonus** +1
- **Check Penalty** –6
- **Arcane Spell Failure** 40%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 800 gp
- **Weight** 45 lb.

^stats

Although as restrictive as normal half-plate for most types of movement, articulated half-plate allows a greater freedom to run than other heavy armor. Half-plate does not restrict you to running at only triple your normal speed. Wearing articulate plate requires special training because it allows much freer movement when taking simple steps forward than it does when attempting other kinds of movement, such as jumping or climbing.
