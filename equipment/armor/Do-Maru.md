---
srd-type: "armor"
section: "Equipment"
table-name: "Do-Maru"
category: "medium"
cost-gp: 200
armor-bonus: 5
max-dex: 4
check-penalty: -4
spell-failure: 25
speed-30: 20
speed-20: 15
weight-lb: 30
status: draft
pi-review: 2026-11-23
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: do-maru
    base: breaks-as-metal-armor
    name: "Do-Maru"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 25
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 300
    cost: 20000
    effects:
      - on: Armor
        type: base
        magnitude: 5
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -4
---

# Do-Maru

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +5
- **Max Dex Bonus** +4
- **Check Penalty** –4
- **Arcane Spell Failure** 25%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 200 gp
- **Weight** 30 lb.

^stats

The lightest of all samurai armors, do-maru wraps around your body like a short armored coat. It consists primarily of lamellar and lacks a solid breastplate or sleeves. This permits you greater flexibility than do heavier armors.
