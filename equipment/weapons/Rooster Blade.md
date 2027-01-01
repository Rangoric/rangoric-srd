---
srd-type: "weapon"
section: "Equipment"
table-name: "Blade, rooster"
proficiency: "exotic"
category: "one-handed"
cost-gp: 16
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
weight-lb: 2
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: rooster-blade
    base: breaks-as-one-handed-blade
    name: "Rooster Blade"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 1600
    die-count: 1
    die-sides: 6
    multiplier: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-rooster-blade
    name: "Weapon Proficiency (Rooster Blade)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: rooster-blade
---

# Rooster Blade

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x3
- **Type** Piercing
- **Cost** 16 gp
- **Weight** 2 lb.

^stats

(Xiong Dao) Resembling a flattened all-metal tonfa with elaborate protrusions and a spear-like thrusting head, the rooster blade is used to stab. Rooster blades are normally used in pairs.
