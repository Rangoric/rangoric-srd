---
srd-type: "weapon"
section: "Equipment"
table-name: "Razor, fixed"
proficiency: "simple"
category: "unarmed"
cost-gp: 0.3
damage-small: "1d2"
damage-medium: "1d3"
critical: "x2"
weight-lb: 0.5
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: fixed-razor
    base: breaks-as-light-blade
    name: "Fixed Razor"
    tags: [item, weapon, held, simple, light-weapon, melee, unarmed, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 5
    cost: 30
    die-count: 1
    die-sides: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-fixed-razor
    name: "Weapon Proficiency (Fixed Razor)"
    short-name: "Fixed Razor"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: fixed-razor
---

# Fixed Razor

_Simple light unarmed attack_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x2
- **Type** Slashing
- **Cost** 3 sp
- **Weight** 1/2 lb.

^stats

This highly concealable weapon fits (carefully) in the palm of the hand. The razor blade affixes to a plain brass ring worn on the middle or forefinger. Though it prevents the wearer from making a fist, when pressed, the wearer can make a slashing attack with the slap of an open palm against an opponent. Attacks with fixed razors are considered unarmed.
