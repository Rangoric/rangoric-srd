---
srd-type: "armor"
section: "Equipment"
table-name: "Wooden"
aliases:
  - "Wooden"
category: "light"
cost-gp: 20
armor-bonus: 3
max-dex: 3
check-penalty: -1
spell-failure: 15
speed-30: 30
speed-20: 20
weight-lb: 25
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: wooden-armor
    base: breaks-as-leather-armor
    name: "Wooden Armor"
    tags: [item, armor, light-armor, material/wood]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 2000
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -1
      - on: Armor Replaces Swim Penalty
        type: base
        magnitude: 1
---

# Wooden Armor

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +3
- **Max Dex Bonus** +3
- **Check Penalty** –1
- **Arcane Spell Failure** 15%
- **Speed** Not reduced
- **Cost** 20 gp
- **Weight** 25 lb.

^stats

This suit of leather armor has plates of fire-treated wood sewn over vital areas. Though not as effective as metal armor, it offers better protection than leather alone. Unlike metal armor, the wood is slightly buoyant, and the armor check penalty for [[rangoric-srd/skills/Athletics|Athletics]] checks made to swim is 0.
