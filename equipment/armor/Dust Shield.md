---
srd-type: "shield"
section: "Equipment"
table-name: "Shield, dust"
category: "shield"
cost-gp: 25
armor-bonus: 2
check-penalty: -2
spell-failure: 15
weight-lb: 15
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/shield-default.png]]"
cssclasses: [srd-card, srd-shield]
cards:
  - id: dust-shield
    base: breaks-as-heavy-steel-shield
    name: "Dust Shield"
    tags: [item, shield, held, material/metal]
    settable-values: [size]
    spiked: 1
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - heavy-spiked-shield-bash
    weight: 150
    cost: 2500
    effects:
      - on: Shield
        type: base
        magnitude: 2
      - on: Armor Check Penalty
        type: shield
        magnitude: -2
---

# Dust Shield

_Shield_

![[rangoric-art/pictures/shield-default.png|300]]

- **Shield Bonus** +2
- **Check Penalty** –2
- **Arcane Spell Failure** 15%
- **Cost** 25 gp
- **Weight** 15 lb.

^stats

This shield appears to be nothing but a heavy spiked steel shield. However, it consists of two flat layers enclosing a hollow space that can be filled with dust. When the shield is struck, the force of the blow presses the two layers together, pushing the dust out through the hollow spikes.

A dust shield is quite rare. It gives its wielder the advantage of a surprise attack while defending. The dust usually dazzles the attacker, giving the defender time to strike back. Pepper or other creative ammunition can be used instead of dust.

When an attacker misses an attack roll by an amount equal to the AC bonus of the shield or less, consider the shield hit. The cloud of dust [[rangoric-srd/rules/Special Abilities and Conditions#^dazzled|dazzles]] the attacker for 1d4 rounds, causing him a –1 circumstance penalty to all attack rolls.
