---
srd-type: "armor"
section: "Equipment"
table-name: "Hide mail, crested"
category: "medium"
cost-gp: 50
armor-bonus: 3
max-dex: 5
check-penalty: -3
spell-failure: 20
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
  - id: crested-hide-mail
    base: breaks-as-leather-armor
    name: "Crested Hide Mail"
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

# Crested Hide Mail

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +3
- **Max Dex Bonus** +5
- **Check Penalty** –3
- **Arcane Spell Failure** 20%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 50 gp
- **Weight** 25 lb.

^stats

Crested hide is a unique blend of spiked armor and rawhide, ideal for both offensive and defensive use. On a successful [[rangoric-srd/combat/Combat Maneuvers#Grapple|combat maneuver check]] to grapple, the horn spikes on this armor deal 1d4 points of damage to the victim.
