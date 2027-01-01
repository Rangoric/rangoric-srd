---
srd-type: "armor"
section: "Equipment"
table-name: "Iron mantle"
category: "medium"
cost-gp: 150
armor-bonus: 5
max-dex: 2
check-penalty: -5
spell-failure: 25
speed-30: 20
speed-20: 15
weight-lb: 30
dr-armor-bonus: 3
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/iron-mantle.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: iron-mantle
    base: breaks-as-metal-armor
    name: "Iron Mantle"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 25
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 300
    cost: 15000
    effects:
      - on: Armor
        type: base
        magnitude: 5
      - on: AC
        limit: query-dexterity-modifier
        to: 2
      - on: Armor Check Penalty
        type: armor
        magnitude: -5
---

# Iron Mantle

_Medium armor_

![[rangoric-art/pictures/iron-mantle.png|300]]

- **Armor Bonus** +5
- **Max Dex Bonus** +2
- **Check Penalty** –5
- **Arcane Spell Failure** 25%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 150 gp
- **Weight** 30 lb.

^stats

Iron mantle armor is made from a number of iron plates held together with leather straps, and covers the wearer’s shoulders and chest. Iron mantle armor causes its wearer to suffer only a -3 penalty to Fortitude Defense against nonlethal damage from [[rangoric-srd/rules/Wilderness, Weather, and Environment#Heat Dangers|heat exposure]], instead of the usual -4. Iron mantle armor can be donned in 4 minutes, donned hastily in 1 minute, and removed in 1 minute.
