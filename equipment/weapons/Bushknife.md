---
srd-type: "weapon"
section: "Equipment"
table-name: "Bushknife"
proficiency: "martial"
category: "light"
cost-gp: 10
damage-small: "1d6"
damage-medium: "1d6"
critical: "19–20/x2"
weight-lb: 4
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: bushknife
    base: breaks-as-light-blade
    name: "Bushknife"
    tags: [item, weapon, held, martial, light-weapon, melee, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 40
    cost: 1000
    die-count: 1
    die-sides: 6
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-bushknife
    name: "Weapon Proficiency (Bushknife)"
    short-name: "Bushknife"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: bushknife
---

# Bushknife

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 10 gp
- **Weight** 4 lb.

^stats

Many halflings and rangers use the bushknife as both a weapon and a tool. It has a short, chopping blade that is useful for clearing a way through heavy brush.
