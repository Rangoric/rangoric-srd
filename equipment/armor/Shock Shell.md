---
srd-type: "armor"
section: "Equipment"
table-name: "Shock shell"
category: "medium"
cost-gp: 200
armor-bonus: 5
max-dex: 3
check-penalty: -4
spell-failure: 35
speed-30: 20
speed-20: 15
weight-lb: 25
dr-armor-bonus: 3
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: shock-shell
    base: breaks-as-bone-armor
    name: "Shock Shell"
    tags: [item, armor, medium-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 25
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 20000
    effects:
      - on: Armor
        type: base
        magnitude: 5
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -4
---

# Shock Shell

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +5
- **Max Dex Bonus** +3
- **Check Penalty** –4
- **Arcane Spell Failure** 35%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 200 gp
- **Weight** 25 lb.

^stats

This slightly grotesque approximation of plate mail is made from the carapace and exoskeleton of the deadly [[rangoric-srd/monsters/Shock Beetle|shock beetle]]. Although not as sturdy as metal, shock shell is fairly light, and proves to be quite effective in a fight.
