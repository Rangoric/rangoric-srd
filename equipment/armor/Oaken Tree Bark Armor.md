---
srd-type: "armor"
section: "Equipment"
table-name: "Oaken tree bark armor"
category: "medium"
cost-gp: 50
armor-bonus: 4
max-dex: 3
check-penalty: -4
spell-failure: 20
speed-30: 20
speed-20: 15
weight-lb: 25
dr-armor-bonus: 2
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: oaken-tree-bark-armor
    base: breaks-as-wooden-armor
    name: "Oaken Tree Bark Armor"
    tags: [item, armor, medium-armor, material/wood]
    settable-values: [size, spiked, cost, weight]
    hit-points: 20
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 5000
    effects:
      - on: Armor
        type: base
        magnitude: 4
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -4
---

# Oaken Tree Bark Armor

_Medium armor._ Cost 50 gp; Armor Bonus +4; Maximum Dex Bonus +3; Armor Check Penalty –4; Arcane Spell Failure 20%; Speed 20 ft. (30 ft.), 15 ft. (20 ft.); Weight 25 lb. ^stats

Made from the bark of the oak tree, this armor protects its wearer fairly well.
