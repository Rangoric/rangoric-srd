---
srd-type: "armor"
section: "Equipment"
table-name: "Studded leather"
category: "light"
cost-gp: 25
armor-bonus: 3
max-dex: 5
check-penalty: -1
spell-failure: 15
speed-30: 30
speed-20: 20
weight-lb: 20
status: draft
pi-review: scanned 2026-10-15
tags: [item]
image: "[[rangoric-art/pictures/studded-leather.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: studded-leather
    base: breaks-as-leather-armor
    name: "Studded Leather"
    tags: [item, armor, light-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 200
    cost: 2500
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 5
      - on: Armor Check Penalty
        type: armor
        magnitude: -1
---

# Studded Leather

_Light armor_

![[rangoric-art/pictures/studded-leather.png|300]]

- **Armor Bonus** +3
- **Max Dex Bonus** +5
- **Check Penalty** –1
- **Arcane Spell Failure** 15%
- **Speed** Not reduced
- **Cost** 25 gp
- **Weight** 20 lb.

^stats

Similar to leather armor, this suit is reinforced with small metal studs.
