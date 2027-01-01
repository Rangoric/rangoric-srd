---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, unicorn horn"
proficiency: "exotic"
category: "one-handed"
cost-gp: 15
damage-small: "1d4"
damage-medium: "1d6"
critical: "19–20/x2"
weight-lb: 2
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: unicorn-horn-sword
    base: breaks-as-one-handed-blade
    name: "Unicorn Horn Sword"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 1500
    die-count: 1
    die-sides: 6
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-unicorn-horn-sword
    name: "Weapon Proficiency (Unicorn Horn Sword)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: unicorn-horn-sword
---

# Unicorn Horn Sword

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 15 gp
- **Weight** 2 lb.

^stats

(_Lin Jiao Dao_): A short, broad-bladed sword, the unicorn horn sword has a forward-curving blade, a rear-facing hook, and a sharp crescent-shaped handguard. Unicorn horn swords are normally used in pairs.
