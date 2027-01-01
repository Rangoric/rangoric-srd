---
srd-type: "weapon"
section: "Equipment"
table-name: "Alchemical cartridge, entangling shot"
category: "ammunition"
cost-gp: 40
used-with: "firearms"
status: draft
pi-review: 2026-11-10
tags: [item]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: entangling-shot-cartridge
    name: "Entangling Shot Cartridge"
    tags: [item, weapon, ammunition, ammunition-kind/scatter-cartridge]
    settable-values: [material, alignment]
    cost: 4000
    scalars:
      - id: quantity
        start: 1
    effects:
      - on: Misfire # increases the misfire value of the firearm it is fired from by 2; no launcher takes it yet
        type: untyped
        magnitude: 2
        for: self
      - on: Load Quicker # makes a Load one step quicker (a standard action becomes a move action, a move action a free action)
        type: alchemical-cartridge
        magnitude: 1
        for: self
---

# Entangling Shot Cartridge

_Ammunition for firearms_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Cost** 40 gp
- **Weight** —

^stats

This mix of black powder and an alchemically treated resin strong enough to survive the shot can only be loaded into a blunderbuss, a dragon pistol, or other scatter weapon. It deals half damage to those hit by a cone attack made with this weapon, and the resin attacks the Reflex of any creature hit by the shot at +5; on a hit, it becomes [[rangoric-srd/rules/Special Abilities and Conditions#^entangled|entangled]] for 2d4 rounds. An entangling shot cartridge increases the firearm's misfire value by 2.
