---
srd-type: "armor"
section: "Equipment"
table-name: "Stone Coat"
category: "heavy"
cost-gp: 500
armor-bonus: 8
max-dex: 0
check-penalty: -7
spell-failure: 40
speed-30: 20
speed-20: 15
weight-lb: 45
status: draft
pi-review: 2026-11-23
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: stone-coat
    base: breaks-as-stone-armor
    name: "Stone Coat"
    tags: [item, armor, heavy-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 40
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 450
    cost: 50000
    effects:
      - on: Armor
        type: base
        magnitude: 8
      - on: AC
        limit: query-dexterity-modifier
        to: 0
      - on: Armor Check Penalty
        type: armor
        magnitude: -7
---

# Stone Coat

_Heavy armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +8
- **Max Dex Bonus** 0
- **Check Penalty** –7
- **Arcane Spell Failure** 40%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Run** x3
- **Cost** 500 gp
- **Weight** 45 lb.

^stats

This weighty breastplate consists of lamellar crafted from stones. It is worn in conjunction with kikko leg protectors (see [[rangoric-srd/equipment/armor/Kikko Armor|kikko armor]]).
