---
srd-type: "armor"
section: "Equipment"
table-name: "Aketon, quilled"
category: "light"
cost-gp: 10
armor-bonus: 1
max-dex: 8
check-penalty: 0
spell-failure: 9
speed-30: 30
speed-20: 20
weight-lb: 15
dr-armor-bonus: 1
damage-reduction: "none"
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: quilled-aketon
    base: breaks-as-cloth-armor
    name: "Quilled Aketon"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 5
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 150
    cost: 1000
    effects:
      - on: Armor
        type: base
        magnitude: 1
      - on: AC
        limit: query-dexterity-modifier
        to: 8
---

# Quilled Aketon

_Light armor._ Cost 10 gp; Armor Bonus +1; Maximum Dex Bonus +8; Armor Check Penalty 0; Arcane Spell Failure 9%; Speed 30 ft. (30 ft.), 20 ft. (20 ft.); Weight 15 lb. ^stats

Sometimes called an arming doublet, this is a heavy, quilted garment is usually worn as protective cushioning beneath a full suit of plate armor. A standard aketon is really nothing more than unembellished padded armor, often with hooks and eyelets embedded in it for securing pieces of plate. Occasionally, one has strips of chain mail attached to the parts that typically remain exposed by overlaying armor and equipment.

A quilled aketon has razor sharp bone quills sewn into it and is intended to be worn unaccompanied by other pieces. Any opponent that grapples with the quilled warrior must make a Dexterity check (DC 25) each round or take 1d4 points of damage. Some coat the quills with a poisonous gel that causes additional damage if it hits the wounded opponent, but this is an exceptionally risky tactic for the wearer.
