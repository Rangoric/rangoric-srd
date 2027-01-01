---
srd-type: "armor"
section: "Equipment"
table-name: "Bone mail"
category: "medium"
cost-gp: 100
armor-bonus: 5
max-dex: 2
check-penalty: -5
spell-failure: 27
speed-30: 20
speed-20: 15
weight-lb: 35
dr-armor-bonus: 3
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: bone-mail
    base: breaks-as-bone-armor
    name: "Bone Mail"
    tags: [item, armor, medium-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 25
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 350
    cost: 10000
    effects:
      - on: Armor
        type: base
        magnitude: 5
      - on: AC
        limit: query-dexterity-modifier
        to: 2
      - on: Armor Check Penalty
        type: armor
        magnitude: -5
---

# Bone Mail

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +5
- **Max Dex Bonus** +2
- **Check Penalty** –5
- **Arcane Spell Failure** 27%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 100 gp
- **Weight** 35 lb.

^stats

An unusual twist in chainmail design, the bone armor has become the pride of many barbarians. Over the course of their adventuring, many of these warriors take to collecting the bones of their hunting targets. Once they have collected enough bones, they can be crafted into an ornamental suit of bone mail.
