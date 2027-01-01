---
srd-type: "weapon"
section: "Equipment"
table-name: "Alchemical cartridge, salt shot"
category: "ammunition"
cost-gp: 12
used-with: "firearms"
status: draft
pi-review: 2026-11-10
tags: [item]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: salt-shot-cartridge
    name: "Salt Shot Cartridge"
    tags: [item, weapon, ammunition, ammunition-kind/scatter-cartridge]
    settable-values: [material, alignment]
    cost: 1200
    scalars:
      - id: quantity
        start: 1
    effects:
      - on: Deals Nonlethal # deals nonlethal damage; no card is a scatter weapon's cone attack yet, so no launcher takes it
        type: base
        magnitude: 1
        for: self
      - on: Misfire # increases the misfire value of the firearm it is fired from by 1
        type: untyped
        magnitude: 1
        for: self
      - on: Load Quicker # makes a Load one step quicker (a standard action becomes a move action, a move action a free action)
        type: alchemical-cartridge
        magnitude: 1
        for: self
---

# Salt Shot Cartridge

_Ammunition for firearms_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Cost** 12 gp
- **Weight** —

^stats

This mix of black powder and rock salt can only be loaded into a blunderbuss, a dragon pistol, or other scatter weapon. It deals nonlethal instead of lethal damage, and increases the misfire value by 1. You can only use it with a scatter weapon's cone attack.
