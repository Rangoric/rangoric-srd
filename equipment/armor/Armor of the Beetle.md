---
srd-type: "armor"
section: "Equipment"
table-name: "Armor of the beetle"
category: "heavy"
cost-gp: 2000
armor-bonus: 9
max-dex: 0
check-penalty: -8
spell-failure: 45
speed-30: 20
speed-20: 15
weight-lb: 60
dr-armor-bonus: 5
damage-reduction: "4/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: armor-of-the-beetle
    base: breaks-as-metal-armor
    name: "Armor of the Beetle"
    tags: [item, armor, heavy-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 45
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 600
    cost: 200000
    effects:
      - on: Armor
        type: base
        magnitude: 9
      - on: AC
        limit: query-dexterity-modifier
        to: 0
      - on: Armor Check Penalty
        type: armor
        magnitude: -8
---

# Armor of the Beetle

_Heavy armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +9
- **Max Dex Bonus** 0
- **Check Penalty** –8
- **Arcane Spell Failure** 45%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Run** x3
- **Cost** 2,000 gp
- **Weight** 60 lb.

^stats

This armor is similar to full plate, except that it is even heavier and special care has been taken to reinforcing the weak points in armor such as joints and midpoints. The down-side is that this limits the range of movement of the wearer slightly. Many adventurers who brave the underground prefer this armor due to the fact that it increases the chances of surviving any sort of cave-in. While wearing this armor, a character caught in the bury zone of a [[rangoric-srd/rules/Wilderness, Weather, and Environment#Cave-Ins and Collapses (CR 8)|structural collapse]] sustains only 1d6 points of damage rather than the standard 3d6, and takes only 1d4 points of damage per round if pinned.
