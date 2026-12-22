---
srd-type: "armor"
section: "Equipment"
table-name: "Bardic"
category: "light"
cost-gp: 25
armor-bonus: 2
max-dex: 8
check-penalty: 0
spell-failure: 10
speed-30: 30
speed-20: 20
weight-lb: 15
dr-armor-bonus: 1
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: bardic-armor
    base: breaks-as-leather-armor
    name: "Bardic Armor"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 10
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 150
    cost: 2500
    effects:
      - on: Armor
        type: base
        magnitude: 2
      - on: AC
        limit: query-dexterity-modifier
        to: 8
---

# Bardic Armor

_Light armor._ Cost 25 gp; Armor Bonus +2; Maximum Dex Bonus +8; Armor Check Penalty 0; Arcane Spell Failure 10%; Speed 30 ft. (30 ft.), 20 ft. (20 ft.); Weight 15 lb. ^stats

Bards everywhere prize this finely crafted suit of armor and is typically seen during high profile events. The composition is primarily hardened leather, outfitted with fine, tooled etchings and adorned with several gems.
