---
srd-type: "armor"
section: "Equipment"
table-name: "Clay armor"
category: "medium"
cost-gp: 25
armor-bonus: 3
max-dex: 4
check-penalty: -3
spell-failure: 22
speed-30: 20
speed-20: 15
weight-lb: 30
dr-armor-bonus: 2
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: clay-armor
    base: breaks-as-leather-armor
    name: "Clay Armor"
    tags: [item, armor, medium-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 300
    cost: 2500
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -3
---

# Clay Armor

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +3
- **Max Dex Bonus** +4
- **Check Penalty** –3
- **Arcane Spell Failure** 22%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 25 gp
- **Weight** 30 lb.

^stats

More of a breastplate than an actual suit of armor, many barbarians use dried clay and strips of weathered leather to create a unique looking armor. The clay armor is usually tooled with symbols that represent the tribe.
