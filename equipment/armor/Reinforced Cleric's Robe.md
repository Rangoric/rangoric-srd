---
srd-type: "armor"
section: "Equipment"
table-name: "Cleric's robe, reinforced"
category: "light"
cost-gp: 30
armor-bonus: 2
max-dex: 6
check-penalty: -1
spell-failure: 10
speed-30: 30
speed-20: 20
weight-lb: 5
dr-armor-bonus: 1
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: reinforced-clerics-robe
    base: breaks-as-leather-armor
    name: "Reinforced Cleric's Robe"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 10
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 50
    cost: 3000
    effects:
      - on: Armor
        type: base
        magnitude: 2
      - on: AC
        limit: query-dexterity-modifier
        to: 6
      - on: Armor Check Penalty
        type: armor
        magnitude: -1
---

# Reinforced Cleric's Robe

_Light armor._ Cost 30 gp; Armor Bonus +2; Maximum Dex Bonus +6; Armor Check Penalty –1; Arcane Spell Failure 10%; Speed 30 ft. (30 ft.), 20 ft. (20 ft.); Weight 5 lb. ^stats

These clerical robes have been reinforced with several plates of hardened leather. Their lightweight and nonmetal composition makes them an ideal choice for clerics in the field.
