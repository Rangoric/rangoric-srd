---
srd-type: "armor"
section: "Equipment"
table-name: "Armored Coat"
category: "medium"
cost-gp: 50
armor-bonus: 4
max-dex: 3
check-penalty: -2
spell-failure: 20
speed-30: 20
speed-20: 15
weight-lb: 20
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/armored-coat.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: armored-coat
    base: breaks-as-leather-armor
    name: "Armored Coat"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 20
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 200
    cost: 5000
    effects:
      - on: Armor
        type: base
        magnitude: 4
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -2
---

# Armored Coat

_Medium armor_

![[rangoric-art/pictures/armored-coat.png|300]]

- **Armor Bonus** +4
- **Max Dex Bonus** +3
- **Check Penalty** –2
- **Arcane Spell Failure** 20%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 50 gp
- **Weight** 20 lb.

^stats

This sturdy leather coat is reinforced with metal plates sewn into the lining. An armored coat is more cumbersome than light armor but less effective than most medium armors. The advantage of it is that a person can don it or remove it as a move action (there is no “don hastily” option for an armored coat). If worn over other armor, use the better AC bonus and worse value in all other categories; an armored coat has no effect if worn with heavy armor. The only magic effects that apply are those of armor, clothing, or items worn on top.
