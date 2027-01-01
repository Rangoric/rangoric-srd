---
srd-type: "armor"
section: "Equipment"
table-name: "Hauberk"
category: "medium"
cost-gp: 125
armor-bonus: 3
max-dex: 4
check-penalty: -2
spell-failure: 20
speed-30: 20
speed-20: 15
weight-lb: 25
dr-armor-bonus: 2
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: hauberk
    base: breaks-as-metal-armor
    name: "Hauberk"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 12500
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -2
---

# Hauberk

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +3
- **Max Dex Bonus** +4
- **Check Penalty** –2
- **Arcane Spell Failure** 20%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 125 gp
- **Weight** 25 lb.

^stats

A hauberk is a one-piece set of chain armor. It is similar to a chain shirt, except that it hangs lower, to just below the knee. Most hauberks have a hood attached that protects the wearer’s head. A hauberk is cheaper and easier to manufacture than regular chainmail.
