---
srd-type: "weapon"
section: "Equipment"
table-name: "Arrows, blunt (20)"
aliases:
  - "Arrow, Blunt"
proficiency: "martial"
category: "ammunition"
cost-gp: 2
weight-lb: 3
quantity: 20
used-with: "bows"
status: draft
pi-review: 2026-11-23
tags: [item]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: blunt-arrows
    name: "Blunt Arrows"
    tags: [item, weapon, ammunition, ammunition-kind/arrows]
    settable-values: [size, material, alignment]
    weight: 30
    weight-per: 20
    cost: 200
    scalars:
      - id: quantity
        start: 20
    effects:
      - on: Nonlethal Choice Allowed # a bow's attack made with these can deal nonlethal damage by choice (Deal Nonlethal Damage)
        type: base
        magnitude: 1
        for: self
---

# Blunt Arrows

_Ammunition (20) for bows_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Cost** 2 gp
- **Weight** 3 lb.

^stats

These arrows have rounded wooden tips that deal bludgeoning damage rather than piercing. An archer can use a blunt arrow to deal nonlethal damage (at the normal –4 attack penalty for using a lethal weapon to deal nonlethal damage).
