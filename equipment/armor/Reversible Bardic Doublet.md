---
srd-type: "armor"
section: "Equipment"
table-name: "Doublet, reversible bardic"
category: "light"
cost-gp: 20
armor-bonus: 1
max-dex: 10
check-penalty: 0
spell-failure: 7
speed-30: 30
speed-20: 20
weight-lb: 10
dr-armor-bonus: 1
damage-reduction: "none"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: reversible-bardic-doublet
    base: breaks-as-leather-armor
    name: "Reversible Bardic Doublet"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 5
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 100
    cost: 2000
    effects:
      - on: Armor
        type: base
        magnitude: 1
      - on: AC
        limit: query-dexterity-modifier
        to: 10
---

# Reversible Bardic Doublet

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +1
- **Max Dex Bonus** +10
- **Check Penalty** 0
- **Arcane Spell Failure** 7%
- **Speed** Not reduced
- **Cost** 20 gp
- **Weight** 10 lb.

^stats

This doublet is a close-fitting jacket, with or without sleeves, that appears to be an ordinary piece of clothing. It has several plates of hardened leather sewn between two separate layers of the fabric. These plates are sewn to the inside in such a way that the doublet still moves inconspicuously.
