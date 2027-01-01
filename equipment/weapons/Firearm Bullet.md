---
srd-type: "weapon"
section: "Equipment"
table-name: "Firearm bullet, 1"
category: "ammunition"
cost-gp: 1
bulk-name: "Firearm bullet, 30"
bulk-cost-gp: 30
bulk-weight-lb: 0.5
used-with: "firearms"
status: draft
pi-review: 2026-11-10
tags: [item]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: firearm-bullet
    name: "Firearm Bullet"
    tags: [item, weapon, ammunition, ammunition-kind/early-firearm]
    settable-values: [size, material, alignment]
    weight: 5
    weight-per: 30
    cost: 100
    scalars:
      - id: quantity
        start: 1
    decks:
      - round-loading # holds Loaded Nonproficiently while a nonproficient character's round is in a gun
---

# Firearm Bullet

_Ammunition for firearms_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Cost** 1 gp
- **Weight** —
- **Firearm bullet, 30** 30 gp, 1/2 lb.

^stats

The ammunition of most one-handed and two-handed firearms, firearm bullets typically take the form of small balls of lead or some other metal.
