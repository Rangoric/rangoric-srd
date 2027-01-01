---
srd-type: "weapon"
section: "Equipment"
table-name: "Alchemical cartridge, paper, bullet or pellet"
category: "ammunition"
cost-gp: 12
used-with: "firearms"
status: draft
pi-review: 2026-11-10
tags: [item]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: paper-cartridge
    name: "Paper Cartridge"
    tags: [item, weapon, ammunition, ammunition-kind/early-firearm]
    settable-values: [material, alignment]
    cost: 1200
    scalars:
      - id: quantity
        start: 1
    decks:
      - round-loading # holds Loaded Nonproficiently while a nonproficient character's round is in a gun
    effects:
      - on: Misfire # increases the misfire value of the firearm it is fired from by 1
        type: untyped
        magnitude: 1
        for: self
      - on: Load Quicker # makes a Load one step quicker (a standard action becomes a move action, a move action a free action)
        type: alchemical-cartridge
        magnitude: 1
        for: self
---

# Paper Cartridge

_Ammunition for firearms_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Cost** 12 gp
- **Weight** —

^stats

This simple mix of black powder and either pellets or a bullet increases the misfire value by 1.
