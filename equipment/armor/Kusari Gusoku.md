---
srd-type: "armor"
section: "Equipment"
table-name: "Kusari Gusoku"
category: "heavy"
cost-gp: 350
armor-bonus: 7
max-dex: 1
check-penalty: -7
spell-failure: 35
speed-30: 20
speed-20: 15
weight-lb: 45
status: draft
pi-review: 2026-11-23
tags: [item]
cards:
  - id: kusari-gusoku
    base: breaks-as-metal-armor
    name: "Kusari Gusoku"
    tags: [item, armor, heavy-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 35
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 450
    cost: 35000
    effects:
      - on: Armor
        type: base
        magnitude: 7
      - on: AC
        limit: query-dexterity-modifier
        to: 1
      - on: Armor Check Penalty
        type: armor
        magnitude: -7
---

# Kusari Gusoku

_Heavy armor._ Cost 350 gp; Armor Bonus +7; Maximum Dex Bonus +1; Armor Check Penalty –7; Arcane Spell Failure 35%; Speed 20 ft. (2) (30 ft.), 15 ft. (2) (20 ft.); Weight 45 lb. ^stats

Kusari gusoku is similar to [[rangoric-srd/equipment/armor/Tatami-Do|tatami-do]] armor; however, a katabira—a type of chain jacket—is worn in place of the chest armor.
