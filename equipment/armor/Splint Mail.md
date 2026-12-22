---
srd-type: "armor"
section: "Equipment"
table-name: "Splint mail"
category: "heavy"
cost-gp: 200
armor-bonus: 6
max-dex: 0
check-penalty: -7
spell-failure: 40
speed-30: 20
speed-20: 15
weight-lb: 45
status: draft
pi-review: scanned 2026-10-15
tags: [item]
cards:
  - id: splint-mail
    base: breaks-as-metal-armor
    name: "Splint Mail"
    tags: [item, armor, heavy-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 30
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 450
    cost: 20000
    effects:
      - on: Armor
        type: base
        magnitude: 6
      - on: AC
        limit: query-dexterity-modifier
        to: 0
      - on: Armor Check Penalty
        type: armor
        magnitude: -7
---

# Splint Mail

_Heavy armor._ Cost 200 gp; Armor Bonus +6; Maximum Dex Bonus 0; Armor Check Penalty –7; Arcane Spell Failure 40%; Speed 20 ft. (2) (30 ft.), 15 ft. (2) (20 ft.); Weight 45 lb. ^stats

Splint mail is made up of metal strips, like banded mail. The suit includes gauntlets.
