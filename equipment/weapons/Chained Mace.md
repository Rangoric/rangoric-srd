---
srd-type: "weapon"
section: "Equipment"
table-name: "Mace, chained"
proficiency: "simple"
category: "one-handed"
cost-gp: 75
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
weight-lb: 12
damage-type: "Bludgeoning"
special: ["trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: chained-mace
    base: breaks-as-one-handed-hafted
    name: "Chained Mace"
    tags: [item, weapon, held, simple, one-handed, melee, trip, disarm, weapon-group/flails]
    settable-values: [size, uses]
    weight: 120
    cost: 7500
    die-count: 1
    die-sides: 8
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-chained-mace
    name: "Weapon Proficiency (Chained Mace)"
    short-name: "Chained Mace"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: chained-mace
---

# Chained Mace

_Simple one-handed melee weapon (trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 75 gp
- **Weight** 12 lb.

^stats

A chained mace functions exactly like a heavy mace until its head is removed. When twisted, the mace head detaches from the haft and a length of chain slides from the hollow handle. This effectively converts the weapon into a light flail. As a flail, the weapon takes on all the properties for disarming or tripping as a regular flail. Changing from one weapon to the other is a move action unless the wielder has the Quick Draw feat (where such a transformation is considered a free action).
