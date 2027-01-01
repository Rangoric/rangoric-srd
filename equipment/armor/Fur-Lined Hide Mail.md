---
srd-type: "armor"
section: "Equipment"
table-name: "Hide mail, fur-lined"
category: "medium"
cost-gp: 50
armor-bonus: 3
max-dex: 5
check-penalty: -3
spell-failure: 23
speed-30: 20
speed-20: 15
weight-lb: 25
dr-armor-bonus: 2
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/fur-lined-hide-mail.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: fur-lined-hide-mail
    base: breaks-as-leather-armor
    name: "Fur-Lined Hide Mail"
    tags: [item, armor, medium-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 5000
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 5
      - on: Armor Check Penalty
        type: armor
        magnitude: -3
---

# Fur-Lined Hide Mail

_Medium armor_

![[rangoric-art/pictures/fur-lined-hide-mail.png|300]]

- **Armor Bonus** +3
- **Max Dex Bonus** +5
- **Check Penalty** –3
- **Arcane Spell Failure** 23%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 50 gp
- **Weight** 25 lb.

^stats

Made from hardened layers of leather, this armor is adorned with soft fur around the neck and waistline. Druids who are learned in the ways of armor craft often create this type of armor for themselves.
