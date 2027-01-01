---
srd-type: "armor"
section: "Equipment"
table-name: "Tatami-Do"
category: "heavy"
cost-gp: 1000
armor-bonus: 7
max-dex: 3
check-penalty: -6
spell-failure: 35
speed-30: 20
speed-20: 15
weight-lb: 45
status: draft
pi-review: 2026-11-23
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: tatami-do
    base: breaks-as-metal-armor
    name: "Tatami-Do"
    tags: [item, armor, heavy-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 35
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 450
    cost: 100000
    effects:
      - on: Armor
        type: base
        magnitude: 7
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -6
---

# Tatami-Do

_Heavy armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +7
- **Max Dex Bonus** +3
- **Check Penalty** –6
- **Arcane Spell Failure** 35%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Run** x3
- **Cost** 1,000 gp
- **Weight** 45 lb.

^stats

Worn by samurai as a lighter-weight alternative to o-yoroi, tatami-do is a full-body field armor that combines both metal lamellar and kikko components into a suit of mail with a cloth backing. It typically includes a collapsible kabuto helmet or an armored hood, a set of gauntlets, and arm, shoulder, and thigh guards.
