---
srd-type: "shield"
section: "Equipment"
table-name: "Shield, light steel quickdraw"
category: "shield"
cost-gp: 59
armor-bonus: 1
check-penalty: -2
spell-failure: 5
weight-lb: 7
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/light-shield.png]]"
cssclasses: [srd-card, srd-shield]
cards:
  - id: light-steel-quickdraw-shield
    base: breaks-as-light-steel-shield
    name: "Light Steel Quickdraw Shield"
    tags: [item, shield, held, material/metal]
    settable-values: [size, spiked, cost, weight]
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - light-shield-bash
          - light-spiked-shield-bash
    weight: 70
    cost: 5900
    effects:
      - on: Shield
        type: base
        magnitude: 1
      - on: Armor Check Penalty
        type: shield
        magnitude: -2
---

# Light Steel Quickdraw Shield

_Shield_

![[rangoric-art/pictures/light-shield.png|300]]

- **Shield Bonus** +1
- **Check Penalty** –2
- **Arcane Spell Failure** 5%
- **Cost** 59 gp
- **Weight** 7 lb.

^stats

This light steel shield is specially crafted with a series of straps to allow a character proficient in shields to ready or stow it on her back quickly and easily. If you have a base attack bonus of +1 or higher, you may don or put away a quickdraw shield as a swift action combined with a regular move. If you have the [[rangoric-srd/feats/Two-Weapon Fighting|Two-Weapon Fighting]] feat, you can draw a light or one-handed weapon with one hand and a quickdraw shield with the other in the time it would normally take you to draw one weapon. If you have the [[rangoric-srd/feats/Quick Draw|Quick Draw]] feat, you may don or put away a quickdraw shield as a free action.
