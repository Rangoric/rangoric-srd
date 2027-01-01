---
srd-type: "shield"
section: "Equipment"
table-name: "Klar"
category: "shield"
cost-gp: 12
armor-bonus: 1
check-penalty: -1
spell-failure: 5
weight-lb: 6
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/klar.png]]"
cssclasses: [srd-card, srd-shield]
cards:
  - id: klar
    base: breaks-as-light-wooden-shield
    name: "Klar"
    tags: [item, shield, held, material/wood]
    settable-values: [size]
    spiked: 1
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - light-spiked-shield-bash
    weight: 60
    cost: 1200
    effects:
      - on: Shield
        type: base
        magnitude: 1
      - on: Armor Check Penalty
        type: shield
        magnitude: -1
---

# Klar

_Shield_

![[rangoric-art/pictures/klar.png|300]]

- **Shield Bonus** +1
- **Check Penalty** –1
- **Arcane Spell Failure** 5%
- **Cost** 12 gp
- **Weight** 6 lb.

^stats

The traditional form of this tribal weapon is a short metal blade bound to the skull of a large horned lizard, but a skilled smith can craft one entirely out of metal. A traditional klar counts as a [[rangoric-srd/equipment/armor/Light Wooden Shield|light wooden shield]] with [[rangoric-srd/equipment/armor/Shield Spikes|shield spikes]]; a metal klar counts as a [[rangoric-srd/equipment/armor/Light Steel Shield|light steel shield]] with [[rangoric-srd/equipment/armor/Shield Spikes|shield spikes]].
