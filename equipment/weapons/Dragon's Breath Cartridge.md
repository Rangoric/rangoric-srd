---
srd-type: "weapon"
section: "Equipment"
table-name: "Alchemical cartridge, dragon's breath"
category: "ammunition"
cost-gp: 40
used-with: "firearms"
status: draft
pi-review: 2026-11-10
tags: [item]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dragons-breath-cartridge
    name: "Dragon's Breath Cartridge"
    tags: [item, weapon, ammunition, ammunition-kind/scatter-cartridge]
    settable-values: [material, alignment]
    cost: 4000
    scalars:
      - id: quantity
        start: 1
    effects:
      - on: Load Quicker # makes a Load one step quicker (a standard action becomes a move action, a move action a free action)
        type: alchemical-cartridge
        magnitude: 1
        for: self
---

# Dragon's Breath Cartridge

_Ammunition for firearms_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Cost** 40 gp
- **Weight** —

^stats

This cartridge contains alchemical compounds that, when fired, produce a cone of fire instead of the normal attack of a one-handed or two-handed firearm with the scatter weapon quality. The nonmagical flame deals 2d6 points of fire damage to all targets within the cone of the scatter firearm (+5 vs Reflex; a miss halves). These cartridges cannot be used in firearms that don't have the scatter weapon quality. Because this ammunition attacks Reflex Defense instead of making an attack roll against AC, the misfire rules are slightly different. If you roll a 1 with either of the damage dice, the firearm misfires.
