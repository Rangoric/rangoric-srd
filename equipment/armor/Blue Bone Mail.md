---
srd-type: "armor"
section: "Equipment"
table-name: "Blue bone mail"
category: "heavy"
cost-gp: 1500
armor-bonus: 7
max-dex: 2
check-penalty: -5
spell-failure: 35
speed-30: 20
speed-20: 15
weight-lb: 35
dr-armor-bonus: 4
damage-reduction: "3/–"
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: blue-bone-mail
    base: breaks-as-bone-armor
    name: "Blue Bone Mail"
    tags: [item, armor, heavy-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 35
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 350
    cost: 150000
    effects:
      - on: Armor
        type: base
        magnitude: 7
      - on: AC
        limit: query-dexterity-modifier
        to: 2
      - on: Armor Check Penalty
        type: armor
        magnitude: -5
---

# Blue Bone Mail

_Heavy armor._ Cost 1,500 gp; Armor Bonus +7; Maximum Dex Bonus +2; Armor Check Penalty –5; Arcane Spell Failure 35%; Speed 20 ft. (2) (30 ft.), 15 ft. (2) (20 ft.); Weight 35 lb. ^stats

Blue bone mail is a nonmetallic plate mail made with the bony armor plates of a large beast stitched onto a leather backing. It is similar to gnarled mail, but slightly lighter. Most blue bone mail is unenameled, allowing the soft blue color of the natural bone to stand for itself.
