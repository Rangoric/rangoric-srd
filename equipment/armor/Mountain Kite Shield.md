---
srd-type: "shield"
section: "Equipment"
table-name: "Shield, mountain kite"
category: "shield"
cost-gp: 100
armor-bonus: 3
check-penalty: -3
spell-failure: 25
weight-lb: 20
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/mountain-kite-shield.png]]"
cssclasses: [srd-card, srd-shield]
cards:
  - id: mountain-kite-shield
    base: breaks-as-heavy-steel-shield
    name: "Mountain Kite Shield"
    tags: [item, shield, held, material/metal]
    settable-values: [size, spiked, cost, weight]
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - heavy-shield-bash
          - heavy-spiked-shield-bash
    weight: 200
    cost: 10000
    effects:
      - on: Shield
        type: base
        magnitude: 3
      - on: Armor Check Penalty
        type: shield
        magnitude: -3
---

# Mountain Kite Shield

_Shield_

![[rangoric-art/pictures/mountain-kite-shield.png|300]]

- **Shield Bonus** +3
- **Check Penalty** –3
- **Arcane Spell Failure** 25%
- **Cost** 100 gp
- **Weight** 20 lb.

^stats

Bigger than any shield other than a tower shield, this slab of metal offers great protection but is simply too heavy to wield properly without special training.
