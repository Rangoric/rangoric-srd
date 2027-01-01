---
srd-type: "armor"
section: "Equipment"
table-name: "Heartwood shirt"
category: "light"
cost-gp: 4500
armor-bonus: 4
max-dex: 4
check-penalty: -3
spell-failure: 25
speed-30: 30
speed-20: 20
weight-lb: 25
dr-armor-bonus: 2
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: heartwood-shirt
    base: breaks-as-wooden-armor
    name: "Heartwood Shirt"
    tags: [item, armor, light-armor, material/wood]
    settable-values: [size, spiked, cost, weight]
    hardness: 10
    hit-points: 20
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 450000
    effects:
      - on: Armor
        type: base
        magnitude: 4
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -3
---

# Heartwood Shirt

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +4
- **Max Dex Bonus** +4
- **Check Penalty** –3
- **Arcane Spell Failure** 25%
- **Speed** Not reduced
- **Cost** 4,500 gp
- **Weight** 25 lb.

^stats

Made of specially treated wood grown in secret groves, this is one of the finest and most expensive forms of armor available.

Although made of wood, it has the hardness and hit points of normal steel. This armor may be worn by druids without penalty.
