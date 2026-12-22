---
srd-type: "armor"
section: "Equipment"
table-name: "Bone exoskeleton"
category: "light"
cost-gp: 1300
armor-bonus: 3
max-dex: 6
check-penalty: -2
spell-failure: 15
speed-30: 30
speed-20: 20
weight-lb: 15
dr-armor-bonus: 2
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: bone-exoskeleton
    base: breaks-as-bone-armor
    name: "Bone Exoskeleton"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 150
    cost: 130000
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 6
      - on: Armor Check Penalty
        type: armor
        magnitude: -2
---

# Bone Exoskeleton

_Light armor._ Cost 1,300 gp; Armor Bonus +3; Maximum Dex Bonus +6; Armor Check Penalty –2; Arcane Spell Failure 15%; Speed 30 ft. (30 ft.), 20 ft. (20 ft.); Weight 15 lb. ^stats

Thin strips of bone line the outside of a hide shirt, making this armor both light and durable. Although it offers excellent protection compared to most light armor, it does not have the durability of comparable metal armor. This armor may be worn by druids without penalty.
