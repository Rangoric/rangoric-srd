---
srd-type: "armor"
section: "Equipment"
table-name: "Robe of yew leaves"
category: "light"
cost-gp: 50
armor-bonus: 2
max-dex: 6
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
image: "[[rangoric-art/pictures/robe-of-yew-leaves.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: robe-of-yew-leaves
    base: breaks-as-leather-armor
    name: "Robe of Yew Leaves"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 10
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 50
    cost: 5000
    effects:
      - on: Armor
        type: base
        magnitude: 2
      - on: AC
        limit: query-dexterity-modifier
        to: 6
---

# Robe of Yew Leaves

_Light armor_

![[rangoric-art/pictures/robe-of-yew-leaves.png|300]]

- **Armor Bonus** +2
- **Max Dex Bonus** +6
- **Check Penalty** 0
- **Arcane Spell Failure** 10%
- **Speed** Not reduced
- **Cost** 50 gp
- **Weight** 5 lb.

^stats

Druids have long fashioned their own armor from the bounties of nature, and this unique set of armor is no exception. Fashioned from the leaves of the yew tree and reinforced with thin strips of tanned leather, this armor is both functional and often quite beautiful.
