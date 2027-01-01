---
srd-type: "armor"
section: "Equipment"
table-name: "Kikko"
aliases:
  - "Kikko"
category: "medium"
cost-gp: 250
armor-bonus: 5
max-dex: 4
check-penalty: -3
spell-failure: 20
speed-30: 20
speed-20: 15
weight-lb: 25
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: kikko-armor
    base: breaks-as-metal-armor
    name: "Kikko Armor"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 25
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 25000
    effects:
      - on: Armor
        type: base
        magnitude: 5
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -3
---

# Kikko Armor

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +5
- **Max Dex Bonus** +4
- **Check Penalty** –3
- **Arcane Spell Failure** 20%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 250 gp
- **Weight** 25 lb.

^stats

Kikko armor consists of a clever arrangement of hexagonal plates made from iron and sewn to cloth, granting the wearer greater flexibility than that provided by many armors that afford similar defense. The plates may be left exposed or hidden by a layer of cloth.
