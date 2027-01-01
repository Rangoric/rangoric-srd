---
srd-type: "weapon"
section: "Equipment"
table-name: "Garrote, wire"
proficiency: "simple"
category: "light"
cost-gp: 0.2
damage-small: "1d2"
damage-medium: "1d2"
weight-lb: 0.25
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: wire-garrote
    base: breaks-as-light-metal-hafted
    name: "Wire Garrote"
    tags: [item, weapon, held, simple, light-weapon, melee, weapon-group/close]
    settable-values: [size, uses]
    cost: 20
    die-count: 1
    die-sides: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-wire-garrote
    name: "Weapon Proficiency (Wire Garrote)"
    short-name: "Wire Garrote"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: wire-garrote
---

# Wire Garrote

_Simple light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d2
- **Type** Slashing
- **Cost** 2 sp
- **Weight** 1/4 lb.

^stats

Besides the use implied by its name, this sharp, skin piercing weapon is also useful for subduing opponents in combat. Upon making and maintaining a successful grapple attack with the weapon, follow the normal rules for suffocation. Creatures grappled with this weapon are not able to speak or shout.
