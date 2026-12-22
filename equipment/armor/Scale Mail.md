---
srd-type: "armor"
section: "Equipment"
table-name: "Scale mail"
category: "medium"
cost-gp: 50
armor-bonus: 4
max-dex: 3
check-penalty: -4
spell-failure: 25
speed-30: 20
speed-20: 15
weight-lb: 30
status: draft
pi-review: scanned 2026-10-15
tags: [item]
cards:
  - id: scale-mail
    base: breaks-as-metal-armor
    name: "Scale Mail"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 20
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 300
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

# Scale Mail

_Medium armor._ Cost 50 gp; Armor Bonus +4; Maximum Dex Bonus +3; Armor Check Penalty –4; Arcane Spell Failure 25%; Speed 20 ft. (30 ft.), 15 ft. (20 ft.); Weight 30 lb. ^stats

Scale mail is made up of dozens of small overlapping metal plates. The suit includes gauntlets.
