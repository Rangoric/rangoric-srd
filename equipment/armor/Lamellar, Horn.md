---
srd-type: "armor"
section: "Equipment"
table-name: "Lamellar, horn"
aliases:
  - "Horn Lamellar"
category: "medium"
cost-gp: 100
armor-bonus: 5
max-dex: 3
check-penalty: -4
spell-failure: 25
speed-30: 20
speed-20: 15
weight-lb: 30
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: lamellar-horn
    base: breaks-as-bone-armor
    name: "Lamellar, Horn"
    tags: [item, armor, medium-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 25
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 300
    cost: 10000
    effects:
      - on: Armor
        type: base
        magnitude: 5
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -4
---

# Lamellar, Horn

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +5
- **Max Dex Bonus** +3
- **Check Penalty** –4
- **Arcane Spell Failure** 25%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 100 gp
- **Weight** 30 lb.

^stats

Lamellar is a type of armor in which small plates of various types of materials are strung together in parallel rows using fine cord. Lamellar plates can be constructed from lacquered leather, horn, or even stone, though suits of iron and steel are the most common. Lamellar armor can be crafted into various shapes, including partial pieces such as breastplates, greaves, or even entire coats, and it comes with a set of gauntlets. The properties of specific suits and pieces of lamellar armor are determined by their material.

This is horn lamellar; the others are [[rangoric-srd/equipment/armor/Lamellar, Leather|leather]], [[rangoric-srd/equipment/armor/Lamellar, Steel|steel]], [[rangoric-srd/equipment/armor/Lamellar, Iron|iron]], and [[rangoric-srd/equipment/armor/Lamellar, Stone|stone]].
