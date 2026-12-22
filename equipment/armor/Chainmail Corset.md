---
srd-type: "armor"
section: "Equipment"
table-name: "Chainmail corset"
category: "light"
cost-gp: 50
armor-bonus: 1
max-dex: 6
check-penalty: -1
spell-failure: 10
speed-30: 30
speed-20: 20
weight-lb: 20
dr-armor-bonus: 1
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: chainmail-corset
    base: breaks-as-metal-armor
    name: "Chainmail Corset"
    tags: [item, armor, light-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 5
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 200
    cost: 5000
    effects:
      - on: Armor
        type: base
        magnitude: 1
      - on: AC
        limit: query-dexterity-modifier
        to: 6
      - on: Armor Check Penalty
        type: armor
        magnitude: -1
---

# Chainmail Corset

_Light armor._ Cost 50 gp; Armor Bonus +1; Maximum Dex Bonus +6; Armor Check Penalty –1; Arcane Spell Failure 10%; Speed 30 ft. (30 ft.), 20 ft. (20 ft.); Weight 20 lb. ^stats

Often used by bards, this armor is made of closely linked metal rings and covers the chest and abdomen.
