---
srd-type: "armor"
section: "Equipment"
table-name: "Stoneplate"
category: "heavy"
cost-gp: 1800
armor-bonus: 9
max-dex: 1
check-penalty: -6
spell-failure: 35
speed-30: 15
speed-20: 10
weight-lb: 75
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: stoneplate
    base: breaks-as-stone-armor
    name: "Stoneplate"
    tags: [item, armor, heavy-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 45
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 750
    cost: 180000
    effects:
      - on: Armor
        type: base
        magnitude: 9
      - on: AC
        limit: query-dexterity-modifier
        to: 1
      - on: Armor Check Penalty
        type: armor
        magnitude: -6
      - on: Armor Speed Reductions
        type: base
        magnitude: 2
---

# Stoneplate

_Heavy armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +9
- **Max Dex Bonus** +1
- **Check Penalty** –6
- **Arcane Spell Failure** 35%
- **Speed** 15 ft. (10 ft. if base is 20 ft.)
- **Run** x3
- **Cost** 1,800 gp
- **Weight** 75 lb.

^stats

This armor is crafted by dwarven stonesmiths from alchemically strengthened plates of basalt. Stoneplate is heavy and unwieldy, but offers incredible protection to its wearer. It is primarily used by dwarven druids who cannot wear metal armor.
