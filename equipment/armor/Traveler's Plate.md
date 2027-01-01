---
srd-type: "armor"
section: "Equipment"
table-name: "Traveler's plate"
category: "medium"
cost-gp: 350
armor-bonus: 5
max-dex: 4
check-penalty: -4
spell-failure: 27
speed-30: 20
speed-20: 15
weight-lb: 25
dr-armor-bonus: 3
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: travelers-plate
    base: breaks-as-metal-armor
    name: "Traveler's Plate"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 25
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 35000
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

# Traveler's Plate

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +5
- **Max Dex Bonus** +4
- **Check Penalty** –4
- **Arcane Spell Failure** 27%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 350 gp
- **Weight** 25 lb.

^stats

This light plate armor restricts movement over short distances as normal for medium armor. However, its relatively light weight mitigates the slowing effects for proficient wearers when traveling long distances. Your combat movement rate and run speed are reduced as shown on the armor table, but for overland movement of one hour or more, your speed is not reduced by the armor.
