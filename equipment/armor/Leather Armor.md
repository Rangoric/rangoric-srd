---
srd-type: "armor"
section: "Equipment"
table-name: "Leather"
category: "light"
cost-gp: 10
armor-bonus: 2
max-dex: 6
check-penalty: 0
spell-failure: 10
speed-30: 30
speed-20: 20
weight-lb: 15
status: draft
pi-review: scanned 2026-10-15
tags: [item]
cards:
  - id: leather-armor
    base: breaks-as-leather-armor
    name: "Leather Armor"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 10
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 150
    cost: 1000
    effects:
      - on: Armor
        type: base
        magnitude: 2
      - on: AC
        limit: query-dexterity-modifier
        to: 6
---

# Leather Armor

_Light armor._ Cost 10 gp; Armor Bonus +2; Maximum Dex Bonus +6; Armor Check Penalty 0; Arcane Spell Failure 10%; Speed 30 ft. (30 ft.), 20 ft. (20 ft.); Weight 15 lb. ^stats
