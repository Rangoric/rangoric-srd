---
srd-type: "armor"
section: "Equipment"
table-name: "Chain shirt"
category: "light"
cost-gp: 100
armor-bonus: 4
max-dex: 4
check-penalty: -2
spell-failure: 20
speed-30: 30
speed-20: 20
weight-lb: 25
status: draft
pi-review: scanned 2026-10-15
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: chain-shirt
    base: breaks-as-metal-armor
    name: "Chain Shirt"
    tags: [item, armor, light-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 20
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 10000
    effects:
      - on: Armor
        type: base
        magnitude: 4
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -2
---

# Chain Shirt

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +4
- **Max Dex Bonus** +4
- **Check Penalty** –2
- **Arcane Spell Failure** 20%
- **Speed** Not reduced
- **Cost** 100 gp
- **Weight** 25 lb.

^stats

Covering the torso, this shirt is made up of thousands of interlocking metal rings. A chain shirt comes with a steel cap.
