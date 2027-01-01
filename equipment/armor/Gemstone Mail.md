---
srd-type: "armor"
section: "Equipment"
table-name: "Gemstone mail"
category: "heavy"
cost-gp: 700
armor-bonus: 6
max-dex: 0
check-penalty: -7
spell-failure: 37
speed-30: 20
speed-20: 15
weight-lb: 45
dr-armor-bonus: 3
damage-reduction: "3/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: gemstone-mail
    base: breaks-as-stone-armor
    name: "Gemstone Mail"
    tags: [item, armor, heavy-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 30
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 450
    cost: 70000
    effects:
      - on: Armor
        type: base
        magnitude: 6
      - on: AC
        limit: query-dexterity-modifier
        to: 0
      - on: Armor Check Penalty
        type: armor
        magnitude: -7
---

# Gemstone Mail

_Heavy armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +6
- **Max Dex Bonus** 0
- **Check Penalty** –7
- **Arcane Spell Failure** 37%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Run** x3
- **Cost** 700 gp
- **Weight** 45 lb.

^stats

Gemstone mail is made of a remarkably strong gemlike stone. It is typically black in color, though other colors do exist. Though the suit looks rather large and difficult to manage, its design allows for full range of mobility. The additional fortification granted by this type of armor makes it highly prized among barbarians and fighters.
