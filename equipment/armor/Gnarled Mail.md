---
srd-type: "armor"
section: "Equipment"
table-name: "Gnarled mail"
category: "heavy"
cost-gp: 800
armor-bonus: 7
max-dex: 0
check-penalty: -7
spell-failure: 42
speed-30: 20
speed-20: 15
weight-lb: 50
dr-armor-bonus: 4
damage-reduction: "3/–"
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: gnarled-mail
    base: breaks-as-bone-armor
    name: "Gnarled Mail"
    tags: [item, armor, heavy-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 35
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 500
    cost: 80000
    effects:
      - on: Armor
        type: base
        magnitude: 7
      - on: AC
        limit: query-dexterity-modifier
        to: 0
      - on: Armor Check Penalty
        type: armor
        magnitude: -7
---

# Gnarled Mail

_Heavy armor._ Cost 800 gp; Armor Bonus +7; Maximum Dex Bonus 0; Armor Check Penalty –7; Arcane Spell Failure 42%; Speed 20 ft. (2) (30 ft.), 15 ft. (2) (20 ft.); Weight 50 lb. ^stats

This unusual looking suit of armor is made from the bony external plating of the ravenous [[rangoric-srd/monsters/Gnarl|gnarl]]. This mail is made up of various overlapping plates of bone that are fastened onto a leather backing. A more expensive version is available which is enameled and carefully shaped, giving it a more aesthetically pleasing look. This design work adds an additional 100 gp to the price.
