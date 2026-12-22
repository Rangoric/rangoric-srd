---
srd-type: "armor"
section: "Equipment"
table-name: "Agile Half-Plate"
category: "heavy"
cost-gp: 850
armor-bonus: 8
max-dex: 0
check-penalty: -7
spell-failure: 40
speed-30: 20
speed-20: 15
weight-lb: 55
special: ["no-run-limit"]
status: draft
pi-review: 2026-11-22
tags: [item]
cards:
  - id: agile-half-plate
    base: breaks-as-metal-armor
    name: "Agile Half-Plate"
    tags: [item, armor, heavy-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 40
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 550
    cost: 85000
    effects:
      - on: Armor
        type: base
        magnitude: 8
      - on: AC
        limit: query-dexterity-modifier
        to: 0
      - on: Armor Check Penalty
        type: armor
        magnitude: -7
      - on: Climb and Jump Armor Check Penalty
        type: armor
        magnitude: -4
      - on: Armor Replaces Climb and Jump Penalty
        type: base
        magnitude: 1
      - on: Full Run In Heavy Armor
        type: base
        magnitude: 1
---

# Agile Half-Plate

_Heavy armor._ Cost 850 gp; Armor Bonus +8; Maximum Dex Bonus 0; Armor Check Penalty –7; Arcane Spell Failure 40%; Speed 20 ft. (30 ft.), 15 ft. (20 ft.); Weight 55 lb. ^stats

This style of half-plate is specially crafted in a manner that allows extra maneuverability for some physical activities. The armor check penalty for [[rangoric-srd/skills/Athletics|Athletics]] checks made to climb or jump is only –4 (not doubled; masterwork and mithral versions of this armor reduce this penalty as well as the normal penalty). In addition, unlike most heavy armors, the wearer can still run at quadruple speed instead of triple speed.
