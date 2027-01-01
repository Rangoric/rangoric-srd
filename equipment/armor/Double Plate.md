---
srd-type: "armor"
section: "Equipment"
table-name: "Double plate"
category: "heavy"
cost-gp: 3500
armor-bonus: 12
max-dex: 0
check-penalty: -8
spell-failure: 50
speed-30: 15
speed-20: 10
weight-lb: 100
dr-armor-bonus: 6
damage-reduction: "6/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: double-plate
    base: breaks-as-metal-armor
    name: "Double Plate"
    tags: [item, armor, heavy-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 60
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 1000
    cost: 350000
    effects:
      - on: Armor
        type: base
        magnitude: 12
      - on: AC
        limit: query-dexterity-modifier
        to: 0
      - on: Armor Check Penalty
        type: armor
        magnitude: -8
      - on: Armor Speed Reductions
        type: base
        magnitude: 2
---

# Double Plate

_Heavy armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +12
- **Max Dex Bonus** 0
- **Check Penalty** –8
- **Arcane Spell Failure** 50%
- **Speed** 15 ft. (10 ft. if base is 20 ft.)
- **Run** x3
- **Cost** 3,500 gp
- **Weight** 100 lb.

^stats

Double plate is rare, although it is occasionally crafted for the truly stalwart. As the name implies, double plate is full plate armor made from extra-thick pieces of metal. A Strength of 16 is required to even be able to stand and walk in this armor. This is the best protection money can buy, however, and most professional warriors set their sights on enchanting a suit as soon as their skills and coin purse allows. While the slower speed of this armor might seem a disadvantage, most warriors offset this with _[[rangoric-srd/magic-items/wondrous-items/Leggings of Mobility|leggings of mobility]]_ or _boots of striding and springing_.
