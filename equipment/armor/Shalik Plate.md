---
srd-type: "armor"
section: "Equipment"
table-name: "Shalik plate"
category: "medium"
cost-gp: 4000
armor-bonus: 7
max-dex: 3
check-penalty: -4
spell-failure: 25
speed-30: 20
speed-20: 15
weight-lb: 30
dr-armor-bonus: 4
damage-reduction: "3/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: shalik-plate
    base: breaks-as-metal-armor
    name: "Shalik Plate"
    tags: [item, armor, medium-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 35
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 300
    cost: 400000
    effects:
      - on: Armor
        type: base
        magnitude: 7
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -4
---

# Shalik Plate

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +7
- **Max Dex Bonus** +3
- **Check Penalty** –4
- **Arcane Spell Failure** 25%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 4,000 gp
- **Weight** 30 lb.

^stats

Shalik plate is extremely rare, as it must be created in its entirety by someone with skill as an artificer. Shalik plate is essentially a duplicate of metallic plate armor made out of the artificial material shalik. Shalik plate is nonmetallic, light, and durable. It never rusts, decays or tarnishes, and wipes clean easily with a damp cloth. Its only drawback is that it can only be repaired magically (usually a _mending_ spell is sufficient).
