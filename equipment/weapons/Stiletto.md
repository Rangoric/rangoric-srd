---
srd-type: "weapon"
section: "Equipment"
table-name: "Stiletto"
proficiency: "simple"
category: "light"
cost-gp: 4
damage-small: "1d3"
damage-medium: "1d4"
critical: "19–20/x2"
weight-lb: 1
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: stiletto
    base: breaks-as-light-blade
    name: "Stiletto"
    tags: [item, weapon, held, simple, light-weapon, melee, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 10
    cost: 400
    die-count: 1
    die-sides: 4
    threat: 2
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-stiletto
    name: "Weapon Proficiency (Stiletto)"
    short-name: "Stiletto"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: stiletto
---

# Stiletto

_Simple light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** 19–20/x2
- **Type** Piercing
- **Cost** 4 gp
- **Weight** 1 lb.

^stats

This is a dagger with an exceptionally long and thin blade designed to penetrate the joints and seams of armor. Stilettos gain a +2 bonus to attack rolls when used against Medium or Heavy armor. The stiletto is not balanced and cannot be thrown.
