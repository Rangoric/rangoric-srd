---
srd-type: "armor"
section: "Equipment"
table-name: "Woven cord"
category: "light"
cost-gp: 10
armor-bonus: 1
max-dex: 7
check-penalty: -1
spell-failure: 5
speed-30: 30
speed-20: 20
weight-lb: 10
dr-armor-bonus: 1
damage-reduction: "none"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: woven-cord-armor
    base: breaks-as-cloth-armor
    name: "Woven Cord Armor"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 5
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 100
    cost: 1000
    effects:
      - on: Armor
        type: base
        magnitude: 1
      - on: AC
        limit: query-dexterity-modifier
        to: 7
      - on: Armor Check Penalty
        type: armor
        magnitude: -1
---

# Woven Cord Armor

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +1
- **Max Dex Bonus** +7
- **Check Penalty** –1
- **Arcane Spell Failure** 5%
- **Speed** Not reduced
- **Cost** 10 gp
- **Weight** 10 lb.

^stats

This armor is made from woven raffia fibers. Though not as flexible as leather armor, woven cord armor offers superior ventilation. Woven armor causes its wearer to suffer only a -1 penalty to Fortitude Defense against nonlethal damage from [[rangoric-srd/rules/Wilderness, Weather, and Environment#Heat Dangers|heat exposure]], instead of the usual -4. Woven armor can be donned in 1 minute, donned hastily in 5 rounds, and removed in 1 minute.
