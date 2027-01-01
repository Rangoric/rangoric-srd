---
srd-type: "armor"
section: "Equipment"
table-name: "Lamellar, steel"
aliases:
  - "Steel Lamellar"
category: "medium"
cost-gp: 150
armor-bonus: 6
max-dex: 3
check-penalty: -5
spell-failure: 25
speed-30: 20
speed-20: 15
weight-lb: 35
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: lamellar-steel
    base: breaks-as-metal-armor
    name: "Lamellar, Steel"
    tags: [item, armor, medium-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 30
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 350
    cost: 15000
    effects:
      - on: Armor
        type: base
        magnitude: 6
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -5
---

# Lamellar, Steel

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +6
- **Max Dex Bonus** +3
- **Check Penalty** –5
- **Arcane Spell Failure** 25%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 150 gp
- **Weight** 35 lb.

^stats

Lamellar is a type of armor in which small plates of various types of materials are strung together in parallel rows using fine cord. Lamellar plates can be constructed from lacquered leather, horn, or even stone, though suits of iron and steel are the most common. Lamellar armor can be crafted into various shapes, including partial pieces such as breastplates, greaves, or even entire coats, and it comes with a set of gauntlets. The properties of specific suits and pieces of lamellar armor are determined by their material.

This is steel lamellar; the others are [[rangoric-srd/equipment/armor/Lamellar, Leather|leather]], [[rangoric-srd/equipment/armor/Lamellar, Horn|horn]], [[rangoric-srd/equipment/armor/Lamellar, Iron|iron]], and [[rangoric-srd/equipment/armor/Lamellar, Stone|stone]].
