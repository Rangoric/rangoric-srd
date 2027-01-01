---
srd-type: "armor"
section: "Equipment"
table-name: "Double leather"
category: "light"
cost-gp: 20
armor-bonus: 3
max-dex: 4
check-penalty: -3
spell-failure: 20
speed-30: 30
speed-20: 20
weight-lb: 20
dr-armor-bonus: 2
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: double-leather
    base: breaks-as-leather-armor
    name: "Double Leather"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 200
    cost: 2000
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -3
---

# Double Leather

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +3
- **Max Dex Bonus** +4
- **Check Penalty** –3
- **Arcane Spell Failure** 20%
- **Speed** Not reduced
- **Cost** 20 gp
- **Weight** 20 lb.

^stats

This armor is made from two layers of leather. The inner side is softer, usually made from deer or moose. The outer layer is tanned and strengthened, giving it greater durability. Barbarians often decorate this armor with animal skins or furs to denote their tribe and rank.
