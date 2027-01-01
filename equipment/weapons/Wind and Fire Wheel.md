---
srd-type: "weapon"
section: "Equipment"
table-name: "Wheel, wind and fire"
proficiency: "exotic"
category: "one-handed"
cost-gp: 16
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
weight-lb: 2
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: wind-and-fire-wheel
    base: breaks-as-one-handed-blade
    name: "Wind and Fire Wheel"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 1600
    die-count: 1
    die-sides: 6
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-wind-and-fire-wheel
    name: "Weapon Proficiency (Wind and Fire Wheel)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: wind-and-fire-wheel
---

# Wind and Fire Wheel

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x3
- **Type** Slashing
- **Cost** 16 gp
- **Weight** 2 lb.

^stats

(_Juan Huo Lun_): A beautiful and elaborate weapon, the wind and fire wheel is a sharpened, one-foot diameter metal ring used in melee, the outside edge of which often features three to five small, ornate blades. The wind and fire wheel is normally used in pairs.
