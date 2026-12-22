---
srd-type: "armor"
section: "Equipment"
table-name: "Gemstone mail"
category: "heavy"
cost-gp: 700
armor-bonus: 6
max-dex: 0
check-penalty: -7
spell-failure: 37
speed-30: 20
speed-20: 15
weight-lb: 45
dr-armor-bonus: 3
damage-reduction: "3/–"
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: gemstone-mail
    base: breaks-as-stone-armor
    name: "Gemstone Mail"
    tags: [item, armor, heavy-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 30
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 450
    cost: 70000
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

# Gemstone Mail

_Heavy armor._ Cost 700 gp; Armor Bonus +6; Maximum Dex Bonus 0; Armor Check Penalty –7; Arcane Spell Failure 37%; Speed 20 ft. (2) (30 ft.), 15 ft. (2) (20 ft.); Weight 45 lb. ^stats

Gemstone mail is made of a remarkably strong gemlike stone. It is typically black in color, though other colors do exist. Though the suit looks rather large and difficult to manage, its design allows for full range of mobility. The additional fortification granted by this type of armor makes it highly prized among barbarians and fighters.
