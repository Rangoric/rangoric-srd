---
srd-type: "armor"
section: "Equipment"
table-name: "Brigandine, scaled"
category: "medium"
cost-gp: 100
armor-bonus: 4
max-dex: 3
check-penalty: -4
spell-failure: 27
speed-30: 20
speed-20: 15
weight-lb: 30
dr-armor-bonus: 2
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: scaled-brigandine
    base: breaks-as-bone-armor
    name: "Scaled Brigandine"
    tags: [item, armor, medium-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 20
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 300
    cost: 10000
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

# Scaled Brigandine

_Medium armor._ Cost 100 gp; Armor Bonus +4; Maximum Dex Bonus +3; Armor Check Penalty –4; Arcane Spell Failure 27%; Speed 20 ft. (30 ft.), 15 ft. (20 ft.); Weight 30 lb. ^stats

This intricate set of brigandine armor is made from the scales of the infamous [[rangoric-srd/monsters/Swamp Hellion|swamp hellion]]. Some of the more obscure types of this armor are patterned in mysterious and often eye-catching designs.
