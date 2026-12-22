---
srd-type: "armor"
section: "Equipment"
table-name: "Lamellar Cuirass"
category: "light"
cost-gp: 15
armor-bonus: 2
max-dex: 4
check-penalty: 0
spell-failure: 5
speed-30: 30
speed-20: 20
weight-lb: 8
status: draft
pi-review: 2026-11-23
tags: [item]
cards:
  - id: lamellar-cuirass
    base: breaks-as-leather-armor
    name: "Lamellar Cuirass"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 10
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 80
    cost: 1500
    effects:
      - on: Armor
        type: base
        magnitude: 2
      - on: AC
        limit: query-dexterity-modifier
        to: 4
---

# Lamellar Cuirass

_Light armor._ Cost 15 gp; Armor Bonus +2; Maximum Dex Bonus +4; Armor Check Penalty 0; Arcane Spell Failure 5%; Speed 30 ft. (30 ft.), 20 ft. (20 ft.); Weight 8 lb. ^stats

This armor consists of a light breastplate and shoulder guards made from lacquered leather plates bound together and fitted over a silk shirt.
