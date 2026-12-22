---
srd-type: "armor"
section: "Equipment"
table-name: "Hide, glacier beast"
category: "medium"
cost-gp: 500
armor-bonus: 3
max-dex: 6
check-penalty: -3
spell-failure: 20
speed-30: 20
speed-20: 15
weight-lb: 25
dr-armor-bonus: 2
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: glacier-beast-hide
    base: breaks-as-leather-armor
    name: "Glacier Beast Hide"
    tags: [item, armor, medium-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 50000
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 6
      - on: Armor Check Penalty
        type: armor
        magnitude: -3
---

# Glacier Beast Hide

_Medium armor._ Cost 500 gp; Armor Bonus +3; Maximum Dex Bonus +6; Armor Check Penalty –3; Arcane Spell Failure 20%; Speed 20 ft. (30 ft.), 15 ft. (20 ft.); Weight 25 lb. ^stats

The hide of the legendary [[rangoric-srd/monsters/Glacier Beast|glacier beast]] makes an excellent armor if properly cured and crafted. In addition to its defensive properties, this armor provides its wearer cold resistance 5 due to its excellent heat retention. This armor can be enchanted as any other type of hide armor.
