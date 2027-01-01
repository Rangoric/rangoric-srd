---
srd-type: "weapon"
section: "Equipment"
table-name: "Rhoka Sword"
proficiency: "exotic"
category: "one-handed"
cost-gp: 25
damage-small: "1d6"
damage-medium: "1d8"
critical: "18–20/x2"
weight-lb: 6
damage-type: "Slashing"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: rhoka-sword
    base: breaks-as-one-handed-blade
    name: "Rhoka Sword"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 60
    cost: 2500
    die-count: 1
    die-sides: 8
    threat: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-rhoka-sword
    name: "Weapon Proficiency (Rhoka Sword)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: rhoka-sword
---

# Rhoka Sword

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 18–20/x2
- **Type** Slashing
- **Cost** 25 gp
- **Weight** 6 lb.

^stats

This sword is used almost exclusively by the life-hating urdefhans. The sword is the size of a longsword but consists of two serrated blades placed side by side.
