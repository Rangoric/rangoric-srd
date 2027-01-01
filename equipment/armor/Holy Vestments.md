---
srd-type: "armor"
section: "Equipment"
table-name: "Holy vestments"
category: "light"
cost-gp: 15
armor-bonus: 1
max-dex: 8
check-penalty: -1
spell-failure: 5
speed-30: 30
speed-20: 20
weight-lb: 5
dr-armor-bonus: 1
damage-reduction: "none"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: holy-vestments
    base: breaks-as-cloth-armor
    name: "Holy Vestments"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 5
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 50
    cost: 1500
    effects:
      - on: Armor
        type: base
        magnitude: 1
      - on: AC
        limit: query-dexterity-modifier
        to: 8
      - on: Armor Check Penalty
        type: armor
        magnitude: -1
---

# Holy Vestments

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +1
- **Max Dex Bonus** +8
- **Check Penalty** –1
- **Arcane Spell Failure** 5%
- **Speed** Not reduced
- **Cost** 15 gp
- **Weight** 5 lb.

^stats

Clerical holy vestments are blessed to withstand attacks, protecting their wearers from harm. Often made from silk and wool, these robes are both comfortable and easy to move in. The symbol of the patron deity is often embroidered upon the center of the chest of the robes.
