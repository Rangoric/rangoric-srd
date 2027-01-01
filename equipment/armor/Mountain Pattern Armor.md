---
srd-type: "armor"
section: "Equipment"
table-name: "Mountain Pattern"
aliases:
  - "Mountain Pattern"
category: "medium"
cost-gp: 250
armor-bonus: 6
max-dex: 3
check-penalty: -4
spell-failure: 30
speed-30: 20
speed-20: 15
weight-lb: 40
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: mountain-pattern-armor
    base: breaks-as-metal-armor
    name: "Mountain Pattern Armor"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 30
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 400
    cost: 25000
    effects:
      - on: Armor
        type: base
        magnitude: 6
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -4
---

# Mountain Pattern Armor

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +6
- **Max Dex Bonus** +3
- **Check Penalty** –4
- **Arcane Spell Failure** 30%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 250 gp
- **Weight** 40 lb.

^stats

This medium armor consists of hundreds of small, interlocking pieces of steel shaped to resemble an ancient symbol for the word "mountain." The mail is then riveted to a cloth or leather backing. It is worn like a mail coat and covers your torso, shoulders, and thighs.
