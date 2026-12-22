---
srd-type: "armor"
section: "Equipment"
table-name: "Soft leather half armor"
category: "light"
cost-gp: 5
armor-bonus: 1
max-dex: 8
check-penalty: 0
spell-failure: 7
speed-30: 30
speed-20: 20
weight-lb: 5
dr-armor-bonus: 1
damage-reduction: "none"
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: soft-leather-half-armor
    base: breaks-as-leather-armor
    name: "Soft Leather Half Armor"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 5
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 50
    cost: 500
    effects:
      - on: Armor
        type: base
        magnitude: 1
      - on: AC
        limit: query-dexterity-modifier
        to: 8
---

# Soft Leather Half Armor

_Light armor._ Cost 5 gp; Armor Bonus +1; Maximum Dex Bonus +8; Armor Check Penalty 0; Arcane Spell Failure 7%; Speed 30 ft. (30 ft.), 20 ft. (20 ft.); Weight 5 lb. ^stats

The armor is made from soft leather and crafted to cover the upper torso. It is small enough to be concealed under cleric’s robes, or worn over the top of them as desired.
