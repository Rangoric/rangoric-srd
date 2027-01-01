---
srd-type: "armor"
section: "Equipment"
table-name: "Banded mail"
category: "heavy"
cost-gp: 250
armor-bonus: 6
max-dex: 1
check-penalty: -6
spell-failure: 35
speed-30: 20
speed-20: 15
weight-lb: 35
status: draft
pi-review: scanned 2026-10-15
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: banded-mail
    base: breaks-as-metal-armor
    name: "Banded Mail"
    tags: [item, armor, heavy-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 30
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 350
    cost: 25000
    effects:
      - on: Armor
        type: base
        magnitude: 6
      - on: AC
        limit: query-dexterity-modifier
        to: 1
      - on: Armor Check Penalty
        type: armor
        magnitude: -6
---

# Banded Mail

_Heavy armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +6
- **Max Dex Bonus** +1
- **Check Penalty** –6
- **Arcane Spell Failure** 35%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Run** x3
- **Cost** 250 gp
- **Weight** 35 lb.

^stats

Banded mail is made up of overlapping strips of metal, fastened to a leather backing. The suit includes gauntlets.
