---
srd-type: "armor"
section: "Equipment"
table-name: "Woodweave coat"
category: "medium"
cost-gp: 1500
armor-bonus: 4
max-dex: 3
check-penalty: -3
spell-failure: 25
speed-30: 20
speed-20: 15
weight-lb: 15
dr-armor-bonus: 2
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: woodweave-coat
    base: breaks-as-wooden-armor
    name: "Woodweave Coat"
    tags: [item, armor, medium-armor, material/wood]
    settable-values: [size, spiked, cost, weight]
    hardness: 10
    hit-points: 20
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 150
    cost: 150000
    effects:
      - on: Armor
        type: base
        magnitude: 4
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -3
---

# Woodweave Coat

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +4
- **Max Dex Bonus** +3
- **Check Penalty** –3
- **Arcane Spell Failure** 25%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 1,500 gp
- **Weight** 15 lb.

^stats

Made from woven strips of specially treated wood, this armor is favored by many elven rangers and scouts. Although made of wood, it has the hardness and hit points of normal steel. This armor may be worn by druids without penalty.
