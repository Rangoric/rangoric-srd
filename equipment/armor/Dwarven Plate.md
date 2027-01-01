---
srd-type: "armor"
section: "Equipment"
table-name: "Dwarven plate"
category: "heavy"
cost-gp: 2500
armor-bonus: 10
max-dex: 2
check-penalty: -6
spell-failure: 35
speed-30: 20
speed-20: 15
weight-lb: 55
dr-armor-bonus: 5
damage-reduction: "5/–"
status: draft
pi-review: 2026-12-01
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: dwarven-plate
    base: breaks-as-metal-armor
    name: "Dwarven Plate"
    tags: [item, armor, heavy-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 50
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 550
    cost: 250000
    effects:
      - on: Armor
        type: base
        magnitude: 10
      - on: AC
        limit: query-dexterity-modifier
        to: 2
      - on: Armor Check Penalty
        type: armor
        magnitude: -6
---

# Dwarven Plate

_Heavy armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +10
- **Max Dex Bonus** +2
- **Check Penalty** –6
- **Arcane Spell Failure** 35%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Run** x3
- **Cost** 2,500 gp
- **Weight** 55 lb.

^stats

The pinnacle of dwarven armorsmithing, this is the preferred armor of many dwarf paladins and knights. Without training in the use of such heavy armor, it is difficult to do anything other than walk while wearing dwarven plate.
