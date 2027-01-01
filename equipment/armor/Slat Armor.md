---
srd-type: "armor"
section: "Equipment"
table-name: "Slat armor"
category: "medium"
cost-gp: 30
armor-bonus: 3
max-dex: 4
check-penalty: -3
spell-failure: 25
speed-30: 20
speed-20: 15
weight-lb: 25
dr-armor-bonus: 2
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: slat-armor
    base: breaks-as-wooden-armor
    name: "Slat Armor"
    tags: [item, armor, medium-armor, material/wood]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 3000
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -3
---

# Slat Armor

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +3
- **Max Dex Bonus** +4
- **Check Penalty** –3
- **Arcane Spell Failure** 25%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 30 gp
- **Weight** 25 lb.

^stats

Slat armor is very bulky, and not very maneuverable armor made from rods and slats of wood, braided with sinew and covered by thick hide. It is most useful against slashing and bludgeoning weapons, although piercing weapons may be completely blocked if they happen to strike a slat directly.
