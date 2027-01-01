---
srd-type: "armor"
section: "Equipment"
table-name: "Beaded"
category: "light"
cost-gp: 25
armor-bonus: 2
max-dex: 6
check-penalty: -1
spell-failure: 15
speed-30: 30
speed-20: 20
weight-lb: 15
dr-armor-bonus: 1
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: beaded-armor
    base: breaks-as-leather-armor
    name: "Beaded Armor"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 10
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 150
    cost: 2500
    effects:
      - on: Armor
        type: base
        magnitude: 2
      - on: AC
        limit: query-dexterity-modifier
        to: 6
      - on: Armor Check Penalty
        type: armor
        magnitude: -1
---

# Beaded Armor

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +2
- **Max Dex Bonus** +6
- **Check Penalty** –1
- **Arcane Spell Failure** 15%
- **Speed** Not reduced
- **Cost** 25 gp
- **Weight** 15 lb.

^stats

This armor is made from beads and woven leather cord. This makes the armor highly decorative, yet still provides some degree of protection to the wearer. It is most common among nobility and the priesthood.

Unlike leather armor, beaded armor is quite comfortable in warm weather and high humidity. Beaded armor causes its wearer to suffer only a -2 penalty to Fortitude Defense against nonlethal damage from [[rangoric-srd/rules/Wilderness, Weather, and Environment#Heat Dangers|heat exposure]], instead of the usual -4. Beaded armor can be donned in 1 minute, donned hastily in 5 rounds, and removed in 1 minute.
