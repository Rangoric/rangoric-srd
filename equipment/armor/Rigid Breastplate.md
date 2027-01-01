---
srd-type: "armor"
section: "Equipment"
table-name: "Rigid breastplate"
category: "medium"
cost-gp: 350
armor-bonus: 6
max-dex: 3
check-penalty: -5
spell-failure: 25
speed-30: 20
speed-20: 15
weight-lb: 35
dr-armor-bonus: 3
damage-reduction: "3/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: rigid-breastplate
    base: breaks-as-metal-armor
    name: "Rigid Breastplate"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 30
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 350
    cost: 35000
    effects:
      - on: Armor
        type: base
        magnitude: 6
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -5
---

# Rigid Breastplate

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +6
- **Max Dex Bonus** +3
- **Check Penalty** –5
- **Arcane Spell Failure** 25%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 350 gp
- **Weight** 35 lb.

^stats

This specially constructed breastplate offers more protection than a normal breastplate, but unless its wearer undergoes specific training, it is a great deal more confining. Even with the proper training, the armor is slightly more restrictive than a normal breastplate.
