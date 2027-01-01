---
srd-type: "armor"
section: "Equipment"
table-name: "Elven chain"
category: "light"
cost-gp: 4150
armor-bonus: 3
max-dex: 4
check-penalty: -2
spell-failure: 20
speed-30: 30
speed-20: 20
weight-lb: 20
dr-armor-bonus: 3
damage-reduction: "2/–"
status: draft
pi-review: 2026-12-01
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: elven-chain
    base: breaks-as-metal-armor
    name: "Elven Chain"
    tags: [item, armor, light-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 200
    cost: 415000
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -2
---

# Elven Chain

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +3
- **Max Dex Bonus** +4
- **Check Penalty** –2
- **Arcane Spell Failure** 20%
- **Speed** Not reduced
- **Cost** 4,150 gp
- **Weight** 20 lb.

^stats
