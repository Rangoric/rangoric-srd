---
srd-type: "armor"
section: "Equipment"
table-name: "Lamellar, stone"
aliases:
  - "Stone Lamellar"
category: "heavy"
cost-gp: 500
armor-bonus: 8
max-dex: 0
check-penalty: -7
spell-failure: 40
speed-30: 20
speed-20: 15
weight-lb: 45
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: lamellar-stone
    base: breaks-as-stone-armor
    name: "Lamellar, Stone"
    tags: [item, armor, heavy-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 40
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 450
    cost: 50000
    effects:
      - on: Armor
        type: base
        magnitude: 8
      - on: AC
        limit: query-dexterity-modifier
        to: 0
      - on: Armor Check Penalty
        type: armor
        magnitude: -7
---

# Lamellar, Stone

_Heavy armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +8
- **Max Dex Bonus** 0
- **Check Penalty** –7
- **Arcane Spell Failure** 40%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Run** x3
- **Cost** 500 gp
- **Weight** 45 lb.

^stats

Lamellar is a type of armor in which small plates of various types of materials are strung together in parallel rows using fine cord. Lamellar plates can be constructed from lacquered leather, horn, or even stone, though suits of iron and steel are the most common. Lamellar armor can be crafted into various shapes, including partial pieces such as breastplates, greaves, or even entire coats, and it comes with a set of gauntlets. The properties of specific suits and pieces of lamellar armor are determined by their material.

This is stone lamellar; the others are [[rangoric-srd/equipment/armor/Lamellar, Leather|leather]], [[rangoric-srd/equipment/armor/Lamellar, Horn|horn]], [[rangoric-srd/equipment/armor/Lamellar, Steel|steel]], and [[rangoric-srd/equipment/armor/Lamellar, Iron|iron]].
