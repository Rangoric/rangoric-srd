---
srd-type: "armor"
section: "Equipment"
table-name: "Splint, steelwood"
category: "heavy"
cost-gp: 500
armor-bonus: 6
max-dex: 2
check-penalty: -7
spell-failure: 40
speed-30: 20
speed-20: 15
weight-lb: 40
dr-armor-bonus: 3
damage-reduction: "3/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: steelwood-splint
    base: breaks-as-wooden-armor
    name: "Steelwood Splint"
    tags: [item, armor, heavy-armor, material/wood]
    settable-values: [size, spiked, cost, weight]
    hit-points: 30
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 400
    cost: 50000
    effects:
      - on: Armor
        type: base
        magnitude: 6
      - on: AC
        limit: query-dexterity-modifier
        to: 2
      - on: Armor Check Penalty
        type: armor
        magnitude: -7
---

# Steelwood Splint

_Heavy armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +6
- **Max Dex Bonus** +2
- **Check Penalty** –7
- **Arcane Spell Failure** 40%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Run** x3
- **Cost** 500 gp
- **Weight** 40 lb.

^stats

As its name implies, this sturdy looking suit of splint armor is crafted from the rare and valuable [[rangoric-srd/equipment/Special Materials#^steelwood|steelwood]] tree. It is just as strong and slightly lighter than its more common cousin. No metal pieces are used to make the armor, making it appropriate for characters whose spiritual vows prohibit such things.
