---
srd-type: "armor"
section: "Equipment"
table-name: "Buckskin"
category: "light"
cost-gp: 15
armor-bonus: 3
max-dex: 6
check-penalty: 0
spell-failure: 10
speed-30: 30
speed-20: 20
weight-lb: 15
dr-armor-bonus: 2
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/buckskin-armor.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: buckskin-armor
    base: breaks-as-leather-armor
    name: "Buckskin Armor"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 150
    cost: 1500
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 6
---

# Buckskin Armor

_Light armor_

![[rangoric-art/pictures/buckskin-armor.png|300]]

- **Armor Bonus** +3
- **Max Dex Bonus** +6
- **Check Penalty** 0
- **Arcane Spell Failure** 10%
- **Speed** Not reduced
- **Cost** 15 gp
- **Weight** 15 lb.

^stats

This armor is composed of reinforced buckskin.

Barbarians often gather the skin from young bucks to outfit their villages with this type of armor for tribal wars. Armor of this ilk is often the first set a tribal elder gives to a young barbarian once he comes of age to hunt with the adults.
