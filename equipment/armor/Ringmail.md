---
srd-type: "armor"
section: "Equipment"
table-name: "Ringmail"
category: "medium"
cost-gp: 100
armor-bonus: 5
max-dex: 4
check-penalty: -3
spell-failure: 25
speed-30: 20
speed-20: 15
weight-lb: 30
dr-armor-bonus: 3
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: ringmail
    base: breaks-as-metal-armor
    name: "Ringmail"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 25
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
        magnitude: 5
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -3
---

# Ringmail

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +5
- **Max Dex Bonus** +4
- **Check Penalty** –3
- **Arcane Spell Failure** 25%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 100 gp
- **Weight** 30 lb.

^stats

Large metal rings cover a thick suit of leather armor, providing good flexibility and protection for those used to the armor’s strange fit.
