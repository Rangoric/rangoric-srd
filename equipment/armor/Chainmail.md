---
srd-type: "armor"
section: "Equipment"
table-name: "Chainmail"
category: "medium"
cost-gp: 150
armor-bonus: 5
max-dex: 2
check-penalty: -5
spell-failure: 30
speed-30: 20
speed-20: 15
weight-lb: 40
status: draft
pi-review: scanned 2026-10-15
tags: [item]
cards:
  - id: chainmail
    base: breaks-as-metal-armor
    name: "Chainmail"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 25
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 400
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

# Chainmail

_Medium armor._ Cost 150 gp; Armor Bonus +5; Maximum Dex Bonus +2; Armor Check Penalty –5; Arcane Spell Failure 30%; Speed 20 ft. (30 ft.), 15 ft. (20 ft.); Weight 40 lb. ^stats

Unlike a chain shirt, chainmail covers the legs and arms of the wearer. The suit includes gauntlets.
