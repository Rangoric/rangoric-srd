---
srd-type: "weapon"
section: "Equipment"
table-name: "Earth Breaker"
proficiency: "martial"
category: "two-handed"
cost-gp: 40
damage-small: "1d10"
damage-medium: "2d6"
critical: "x3"
weight-lb: 14
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: earth-breaker
    base: breaks-as-two-handed-hafted
    name: "Earth Breaker"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 140
    cost: 4000
    die-count: 2
    die-sides: 6
    multiplier: 3
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-earth-breaker
    name: "Weapon Proficiency (Earth Breaker)"
    short-name: "Earth Breaker"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: earth-breaker
---

# Earth Breaker

_Martial two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d6 (Small 1d10)
- **Critical** x3
- **Type** Bludgeoning
- **Cost** 40 gp
- **Weight** 14 lb.

^stats

The crude metal of this massive hammer's head ends in multiple blunt spikes that help concentrate the force of a powerful swing down into a smaller, more focused area, allowing it to smash through armor with greater ease. Due to the tremendous size and weight of its head, an earth breaker is poorly balanced, and requires two hands to properly lift and control.
