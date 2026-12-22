---
srd-type: "armor"
section: "Equipment"
table-name: "Lancer's half-plate"
category: "heavy"
cost-gp: 2000
armor-bonus: 7
max-dex: 1
check-penalty: -6
spell-failure: 35
speed-30: 20
speed-20: 15
weight-lb: 50
dr-armor-bonus: 4
damage-reduction: "3/–"
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: lancers-half-plate
    base: breaks-as-metal-armor
    name: "Lancer's Half-Plate"
    tags: [item, armor, heavy-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 35
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 500
    cost: 200000
    effects:
      - on: Armor
        type: base
        magnitude: 7
      - on: AC
        limit: query-dexterity-modifier
        to: 1
      - on: Armor Check Penalty
        type: armor
        magnitude: -6
---

# Lancer's Half-Plate

_Heavy armor._ Cost 2,000 gp; Armor Bonus +7; Maximum Dex Bonus +1; Armor Check Penalty –6; Arcane Spell Failure 35%; Speed 20 ft. (2) (30 ft.), 15 ft. (2) (20 ft.); Weight 50 lb. ^stats

This finely crafted half-plate offers substantial benefits to mounted wearers. If used in conjunction with a military saddle, lancer’s half-plate adds a +2 circumstance bonus on [[rangoric-srd/skills/Animal Handling|Animal Handling]] checks related to staying in the saddle. This bonus stacks with the bonus provided by the military saddle. If you’re knocked unconscious while wearing a lancer’s half-plate and using a military saddle, you have an 85% chance to stay in the saddle (compared to a 75% chance for a military saddle alone).
