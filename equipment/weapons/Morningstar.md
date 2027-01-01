---
srd-type: "weapon"
section: "Equipment"
table-name: "Morningstar"
proficiency: "simple"
category: "one-handed"
cost-gp: 8
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
weight-lb: 6
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/flails]
image: "[[rangoric-art/pictures/morningstar.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: morningstar
    base: breaks-as-one-handed-hafted
    name: "Morningstar"
    tags: [item, weapon, held, simple, one-handed, melee, weapon-group/flails]
    settable-values: [size, uses]
    weight: 60
    cost: 800
    die-count: 1
    die-sides: 8
    damage-types: [bludgeoning, piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-morningstar
    name: "Weapon Proficiency (Morningstar)"
    short-name: "Morningstar"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: morningstar
---

# Morningstar

_Simple one-handed melee weapon_

![[rangoric-art/pictures/morningstar.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Bludgeoning and piercing
- **Cost** 8 gp
- **Weight** 6 lb.

^stats

A morningstar is a spiked metal ball, affixed to the top of a long handle.
