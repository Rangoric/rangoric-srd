---
srd-type: "armor"
section: "Equipment"
table-name: "Fine leather"
category: "light"
cost-gp: 100
armor-bonus: 2
max-dex: 8
check-penalty: 0
spell-failure: 10
speed-30: 30
speed-20: 20
weight-lb: 5
dr-armor-bonus: 1
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: fine-leather
    base: breaks-as-leather-armor
    name: "Fine Leather"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 10
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 50
    cost: 10000
    effects:
      - on: Armor
        type: base
        magnitude: 2
      - on: AC
        limit: query-dexterity-modifier
        to: 8
---

# Fine Leather

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +2
- **Max Dex Bonus** +8
- **Check Penalty** 0
- **Arcane Spell Failure** 10%
- **Speed** Not reduced
- **Cost** 100 gp
- **Weight** 5 lb.

^stats

This armor is very flexible, even compared with regular leather armor. Proficiency with fine leather doesn’t involve learning how to move in it so much as how to use such thin armor as effective protection.
