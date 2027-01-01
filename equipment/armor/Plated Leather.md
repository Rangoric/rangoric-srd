---
srd-type: "armor"
section: "Equipment"
table-name: "Plated leather"
category: "light"
cost-gp: 200
armor-bonus: 4
max-dex: 5
check-penalty: -1
spell-failure: 15
speed-30: 30
speed-20: 20
weight-lb: 25
dr-armor-bonus: 2
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/plated-leather.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: plated-leather
    base: breaks-as-leather-armor
    name: "Plated Leather"
    tags: [item, armor, light-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 20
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
        magnitude: 4
      - on: AC
        limit: query-dexterity-modifier
        to: 5
      - on: Armor Check Penalty
        type: armor
        magnitude: -1
---

# Plated Leather

_Light armor_

![[rangoric-art/pictures/plated-leather.png|300]]

- **Armor Bonus** +4
- **Max Dex Bonus** +5
- **Check Penalty** –1
- **Arcane Spell Failure** 15%
- **Speed** Not reduced
- **Cost** 200 gp
- **Weight** 25 lb.

^stats

This thick leather armor is reinforced with metal plates. The plates cover only large areas of the body, leaving the joints covered only by leather. Plated leather has enough metal components to be vulnerable to the rust monster’s rust ability and similar attacks. Characters not proficient in plated leather find the plates awkward and confining.
