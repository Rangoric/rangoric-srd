---
srd-type: "armor"
section: "Equipment"
table-name: "Taskmaster armor"
category: "heavy"
cost-gp: 400
armor-bonus: 6
max-dex: 1
check-penalty: -5
spell-failure: 40
speed-30: 20
speed-20: 15
weight-lb: 40
dr-armor-bonus: 3
damage-reduction: "3/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: taskmaster-armor
    base: breaks-as-metal-armor
    name: "Taskmaster Armor"
    tags: [item, armor, heavy-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 30
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 400
    cost: 40000
    effects:
      - on: Armor
        type: base
        magnitude: 6
      - on: AC
        limit: query-dexterity-modifier
        to: 1
      - on: Armor Check Penalty
        type: armor
        magnitude: -5
---

# Taskmaster Armor

_Heavy armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +6
- **Max Dex Bonus** +1
- **Check Penalty** –5
- **Arcane Spell Failure** 40%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Run** x3
- **Cost** 400 gp
- **Weight** 40 lb.

^stats

Taskmaster armor is constructed of light copper and etched with silver streaks. The suit is often custom fitted to the wearer.
