---
srd-type: "armor"
section: "Equipment"
table-name: "Bone plate"
category: "medium"
cost-gp: 15
armor-bonus: 3
max-dex: 4
check-penalty: -4
spell-failure: 25
speed-30: 20
speed-20: 15
weight-lb: 22
dr-armor-bonus: 2
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: bone-plate
    base: breaks-as-bone-armor
    name: "Bone Plate"
    tags: [item, armor, medium-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 220
    cost: 1500
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -4
---

# Bone Plate

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +3
- **Max Dex Bonus** +4
- **Check Penalty** –4
- **Arcane Spell Failure** 25%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 15 gp
- **Weight** 22 lb.

^stats

This armor is fashioned from whale rib bones (usually in lengths from 6 inches to 3 feet), and strung together with sealskin. These long bones prove good deflection from enemy weapons.
