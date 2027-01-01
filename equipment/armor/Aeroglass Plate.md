---
srd-type: "armor"
section: "Equipment"
table-name: "Aeroglass plate"
category: "medium"
cost-gp: 1000
armor-bonus: 4
max-dex: 4
check-penalty: -4
spell-failure: 25
speed-30: 20
speed-20: 15
weight-lb: 25
dr-armor-bonus: 2
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: aeroglass-plate
    base: breaks-as-metal-armor
    name: "Aeroglass Plate"
    tags: [item, armor, medium-armor]
    settable-values: [size, spiked, cost, weight]
    hardness: 7
    hit-points: 20
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 100000
    effects:
      - on: Armor
        type: base
        magnitude: 4
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -4
---

# Aeroglass Plate

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +4
- **Max Dex Bonus** +4
- **Check Penalty** –4
- **Arcane Spell Failure** 25%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 1,000 gp
- **Weight** 25 lb.

^stats

This fragile looking creation is actually quite stalwart. It is basically just ordinary plate armor crafted from [[rangoric-srd/equipment/Special Materials#^aeroglass|aeroglass]]. The silvery, transparent nature of the armor gives it a rather unusual look, and many members of the nobility wear this armor simply as a fashion statement. Aeroglass floats in water, and this armor has saved many a brave warrior from a watery grave. The armor provides no bonus on [[rangoric-srd/skills/Athletics|Athletics]] checks to swim; it just keeps the wearer on the surface. It is still possible, though, to weigh oneself down with heavy stones in order to dive.
