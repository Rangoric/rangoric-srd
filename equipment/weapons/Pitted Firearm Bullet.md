---
srd-type: "weapon"
section: "Equipment"
table-name: "Firearm bullet, pitted"
category: "ammunition"
cost-gp: 5
cost-note: "Does not include the cost of poison compound."
used-with: "firearms"
status: draft
pi-review: 2026-11-10
tags: [item]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: pitted-firearm-bullet
    name: "Pitted Firearm Bullet"
    tags: [item, weapon, ammunition, ammunition-kind/early-firearm]
    settable-values: [material, alignment]
    cost: 500
    scalars:
      - id: quantity
        start: 1
    decks:
      - round-loading # holds Loaded Nonproficiently while a nonproficient character's round is in a gun
---

# Pitted Firearm Bullet

_Ammunition for firearms_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Cost** 5 gp (does not include the cost of poison compound)
- **Weight** —

^stats

This ammunition is pitted with a pattern of small pocks into which specially formulated [[rangoric-srd/rules/Afflictions#Poison|poison]] compounds can be applied. A poison compound is a derivative of a standard toxin that is alchemically reduced to a solid form. These can be made from any standard injury or contact poison with an [[rangoric-srd/skills/Alchemy|Alchemy]] check equal to the poison's DC + 4. The cost of purchasing an already prepared poison compound for the purpose of treating pitted bullets is equal to the poison's base cost + 20 gp. Once crafted, the compound can be pasted into the ammunition's pitted design and allowed to harden. Upon completion, the bullet can be fired from an appropriate firearm, releasing the poison compound into its target upon impact, but the poison's DC is reduced by 2. A pitted bullet cannot be used with an alchemical cartridge.
