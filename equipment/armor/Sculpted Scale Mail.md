---
srd-type: "armor"
section: "Equipment"
table-name: "Sculpted scale mail"
category: "medium"
cost-gp: 150
armor-bonus: 4
max-dex: 4
check-penalty: -3
spell-failure: 22
speed-30: 20
speed-20: 15
weight-lb: 30
dr-armor-bonus: 2
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: sculpted-scale-mail
    base: breaks-as-metal-armor
    name: "Sculpted Scale Mail"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 20
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 300
    cost: 15000
    effects:
      - on: Armor
        type: base
        magnitude: 4
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -3
---

# Sculpted Scale Mail

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +4
- **Max Dex Bonus** +4
- **Check Penalty** –3
- **Arcane Spell Failure** 22%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 150 gp
- **Weight** 30 lb.

^stats

This carefully smoothed scale mail is painstakingly crafted so that its scales flex without noticeably separating, and the joints are protected by larger pieces of smooth metal. This makes it very hard for other creatures to hold the wearer. While wearing sculpted scale mail you gain a +4 circumstance bonus to your [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|CMD]] against attempts to [[rangoric-srd/combat/Combat Maneuvers#Grapple|grapple]] you, including attempts to damage or pin you once grappled. Unless trained in the armor, wearers find the joint plates of sculpted scale very restrictive.
