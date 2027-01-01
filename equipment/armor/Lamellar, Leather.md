---
srd-type: "armor"
section: "Equipment"
table-name: "Lamellar, leather"
aliases:
  - "Leather Lamellar"
category: "light"
cost-gp: 60
armor-bonus: 4
max-dex: 3
check-penalty: -2
spell-failure: 20
speed-30: 30
speed-20: 20
weight-lb: 25
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: lamellar-leather
    base: breaks-as-leather-armor
    name: "Lamellar, Leather"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 20
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 6000
    effects:
      - on: Armor
        type: base
        magnitude: 4
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -2
---

# Lamellar, Leather

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +4
- **Max Dex Bonus** +3
- **Check Penalty** –2
- **Arcane Spell Failure** 20%
- **Speed** Not reduced
- **Cost** 60 gp
- **Weight** 25 lb.

^stats

Lamellar is a type of armor in which small plates of various types of materials are strung together in parallel rows using fine cord. Lamellar plates can be constructed from lacquered leather, horn, or even stone, though suits of iron and steel are the most common. Lamellar armor can be crafted into various shapes, including partial pieces such as breastplates, greaves, or even entire coats, and it comes with a set of gauntlets. The properties of specific suits and pieces of lamellar armor are determined by their material.

This is leather lamellar; the others are [[rangoric-srd/equipment/armor/Lamellar, Horn|horn]], [[rangoric-srd/equipment/armor/Lamellar, Steel|steel]], [[rangoric-srd/equipment/armor/Lamellar, Iron|iron]], and [[rangoric-srd/equipment/armor/Lamellar, Stone|stone]].
