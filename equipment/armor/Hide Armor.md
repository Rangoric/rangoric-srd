---
srd-type: "armor"
section: "Equipment"
table-name: "Hide"
category: "medium"
cost-gp: 15
armor-bonus: 3
max-dex: 4
check-penalty: -3
spell-failure: 20
speed-30: 20
speed-20: 15
weight-lb: 25
status: draft
pi-review: scanned 2026-10-15
tags: [item]
cards:
  - id: hide-armor
    base: breaks-as-leather-armor
    name: "Hide Armor"
    tags: [item, armor, medium-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 1500
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -3
---

# Hide Armor

_Medium armor._ Cost 15 gp; Armor Bonus +3; Maximum Dex Bonus +4; Armor Check Penalty –3; Arcane Spell Failure 20%; Speed 20 ft. (30 ft.), 15 ft. (20 ft.); Weight 25 lb. ^stats
