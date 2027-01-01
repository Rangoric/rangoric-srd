---
srd-type: "weapon"
section: "Equipment"
table-name: "Flindbar"
proficiency: "exotic"
category: "one-handed"
cost-gp: 9
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
weight-lb: 6
damage-type: "Bludgeoning and piercing"
special: ["trip", "disarm"]
status: draft
pi-review: 2026-11-16
tags: [item, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: flindbar
    base: breaks-as-one-handed-metal-hafted
    name: "Flindbar"
    tags: [item, weapon, held, exotic, one-handed, melee, trip, disarm, weapon-group/flails]
    settable-values: [size, uses]
    weight: 60
    cost: 900
    die-count: 1
    die-sides: 8
    damage-types: [bludgeoning, piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-flindbar
    name: "Weapon Proficiency (Flindbar)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: flindbar
---

# Flindbar

_Exotic one-handed melee weapon (trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Bludgeoning and piercing
- **Cost** 9 gp
- **Weight** 6 lb.

^stats

This one-handed weapon is similar to a [[rangoric-srd/equipment/weapons/Nunchaku|nunchaku]] in that it consists of a pair of bars linked with heavy chain. However, a flindbar's bars are made of iron and are capped with a ring of spikes or studs. Since it's much heavier than a nunchaku, it is not a light weapon.

When using a flindbar, you get a +2 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm an opponent. You can make [[rangoric-srd/combat/Combat Maneuvers#Trip|trip attacks]] with a flindbar. If you are tripped during your own trip attempt, you can drop the flindbar to avoid being tripped.

This weapon uses the one-handed metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
