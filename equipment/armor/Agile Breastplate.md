---
srd-type: "armor"
section: "Equipment"
table-name: "Agile Breastplate"
category: "medium"
cost-gp: 400
armor-bonus: 6
max-dex: 3
check-penalty: -4
spell-failure: 25
speed-30: 20
speed-20: 15
weight-lb: 25
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/breastplate.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: agile-breastplate
    base: breaks-as-metal-armor
    name: "Agile Breastplate"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 30
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 40000
    effects:
      - on: Armor
        type: base
        magnitude: 6
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -4
      - on: Climb and Jump Armor Check Penalty
        type: armor
        magnitude: -1
      - on: Armor Replaces Climb and Jump Penalty
        type: base
        magnitude: 1
---

# Agile Breastplate

_Medium armor_

![[rangoric-art/pictures/breastplate.png|300]]

- **Armor Bonus** +6
- **Max Dex Bonus** +3
- **Check Penalty** –4
- **Arcane Spell Failure** 25%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 400 gp
- **Weight** 25 lb.

^stats

This breastplate is specially crafted in a manner that allows extra maneuverability for some physical activities. The armor check penalty for [[rangoric-srd/skills/Athletics|Athletics]] checks made to climb or jump is only –1 (masterwork and mithral versions of this armor reduce this penalty as well as the normal penalty).
