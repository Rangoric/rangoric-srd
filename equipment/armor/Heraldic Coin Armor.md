---
srd-type: "armor"
section: "Equipment"
table-name: "Heraldic coin armor"
category: "medium"
cost-gp: 1500
armor-bonus: 5
max-dex: 3
check-penalty: -4
spell-failure: 30
speed-30: 20
speed-20: 15
weight-lb: 30
dr-armor-bonus: 3
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: heraldic-coin-armor
    base: breaks-as-metal-armor
    name: "Heraldic Coin Armor"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 25
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 300
    cost: 150000
    effects:
      - on: Armor
        type: base
        magnitude: 5
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -4
---

# Heraldic Coin Armor

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +5
- **Max Dex Bonus** +3
- **Check Penalty** –4
- **Arcane Spell Failure** 30%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 1,500 gp
- **Weight** 30 lb.

^stats

This unique set of armor is crafted from the various types of coins found in the realms. Everything from copper to the platinum has been used to create intricate patterns, including family crests in some instances. This armor is highly prized by war captains and nobles as a symbol of their status.
