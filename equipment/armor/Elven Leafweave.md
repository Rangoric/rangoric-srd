---
srd-type: "armor"
section: "Equipment"
table-name: "Elven leafweave"
category: "light"
cost-gp: 1350
armor-bonus: 2
max-dex: 6
check-penalty: -2
spell-failure: 10
speed-30: 30
speed-20: 20
weight-lb: 10
dr-armor-bonus: 1
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: elven-leafweave
    base: breaks-as-leather-armor
    name: "Elven Leafweave"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 10
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 100
    cost: 135000
    effects:
      - on: Armor
        type: base
        magnitude: 2
      - on: AC
        limit: query-dexterity-modifier
        to: 6
      - on: Armor Check Penalty
        type: armor
        magnitude: -2
---

# Elven Leafweave

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +2
- **Max Dex Bonus** +6
- **Check Penalty** –2
- **Arcane Spell Failure** 10%
- **Speed** Not reduced
- **Cost** 1,350 gp
- **Weight** 10 lb.

^stats

Made from lacquered leaves by elven crafters, this armor is light, durable, and extremely flexible. Its only disadvantage compared to other light armor is its high price, due mainly to the intricate craftsmanship and rare materials used in its creation. This armor may be worn by druids without penalty.
