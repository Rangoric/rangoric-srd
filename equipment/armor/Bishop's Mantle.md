---
srd-type: "armor"
section: "Equipment"
table-name: "Bishop's mantle"
category: "light"
cost-gp: 100
armor-bonus: 1
max-dex: 8
check-penalty: -1
spell-failure: 10
speed-30: 30
speed-20: 20
weight-lb: 15
dr-armor-bonus: 1
damage-reduction: "none"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: bishops-mantle
    base: breaks-as-metal-armor
    name: "Bishop's Mantle"
    tags: [item, armor, light-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 5
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 150
    cost: 10000
    effects:
      - on: Armor
        type: base
        magnitude: 1
      - on: AC
        limit: query-dexterity-modifier
        to: 8
      - on: Armor Check Penalty
        type: armor
        magnitude: -1
---

# Bishop's Mantle

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +1
- **Max Dex Bonus** +8
- **Check Penalty** –1
- **Arcane Spell Failure** 10%
- **Speed** Not reduced
- **Cost** 100 gp
- **Weight** 15 lb.

^stats

A bishop’s mantle is a short, chain cloak that covers the wearer’s shoulders and upper back. It is so named because it resembles the velvet mantle worn by the clergy of many religions. Although the mantle is not very effective by itself, it can be draped over another suit of armor, its armor bonus stacking with that of the original piece. An enchanted bishop’s mantle is stackable with enchanted armor, although the enhancement bonuses do not stack, only the armor bonuses. If stacked with other armor:

- -2 to max Dex bonus of original armor; can’t go below 0
- -1 to armor check penalty of original armor
- +5% to arcane spell failure percentage of original armor
- Speed reduced to (30 ft.): 20 ft.; (20 ft.): 15 ft. if stacked with armor weighing more than 25 lbs.
