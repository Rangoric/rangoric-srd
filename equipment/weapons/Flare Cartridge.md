---
srd-type: "weapon"
section: "Equipment"
table-name: "Alchemical cartridge, flare"
category: "ammunition"
cost-gp: 10
used-with: "firearms"
status: draft
pi-review: 2026-11-10
tags: [item]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: flare-cartridge
    name: "Flare Cartridge"
    tags: [item, weapon, ammunition, ammunition-kind/early-firearm]
    settable-values: [material, alignment]
    cost: 1000
    scalars:
      - id: quantity
        start: 1
    decks:
      - round-loading # holds Loaded Nonproficiently while a nonproficient character's round is in a gun
    effects:
      - on: Load Quicker # makes a Load one step quicker (a standard action becomes a move action, a move action a free action)
        type: alchemical-cartridge
        magnitude: 1
        for: self
---

# Flare Cartridge

_Ammunition for firearms_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Cost** 10 gp
- **Weight** —

^stats

When a flare cartridge hits its target, it only deals half damage, but the creature struck is [[rangoric-srd/rules/Special Abilities and Conditions#^blinded|blinded]] for 1 round (+5 vs Fortitude; a miss reduces this to [[rangoric-srd/rules/Special Abilities and Conditions#^dazzled|dazzled]]), and creatures within a 20-foot burst are dazzled for 1 round (+5 vs Fortitude). Flare cartridges are also useful for sending up signal flares. Firing a flare cartridge increases the firearm's misfire value by 2 unless it is fired from a blunderbuss or a dragon pistol, in which case doing so only increases the firearm's misfire value by 1. Flares can only be used to attack single creatures; they do not work as a shot for a cone scatter attack.
