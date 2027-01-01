---
srd-type: "weapon"
section: "Equipment"
table-name: "Scizore"
proficiency: "martial"
category: "one-handed"
cost-gp: 20
damage-small: "1d8"
damage-medium: "1d10"
critical: "x2"
weight-lb: 3
damage-type: "Piercing"
special: ["performance"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: scizore
    base: breaks-as-one-handed-blade
    name: "Scizore"
    tags: [item, weapon, held, martial, one-handed, melee, performance-weapon, weapon-group/close]
    settable-values: [size, uses]
    weight: 30
    cost: 2000
    die-count: 1
    die-sides: 10
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-scizore
    name: "Weapon Proficiency (Scizore)"
    short-name: "Scizore"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: scizore
---

# Scizore

_Martial one-handed melee weapon (performance)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x2
- **Type** Piercing
- **Cost** 20 gp
- **Weight** 3 lb.

^stats

The scizore is a hardened tube that fits your forearm, ending in a semicircular blade used for devastating bladed punch attacks. The scizore grants a +1 shield bonus to AC, but if you attack with the blade, you lose the AC bonus that round and take a –1 penalty on attack rolls with the scizore. While wearing a scizore, you cannot use that hand for anything else. A scizore provides a +10 bonus to your CMD against being [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarmed]] of your scizore. Donning a scizore is a full action.

A scizore is a [[rangoric-srd/equipment/Performance (Quality)|performance weapon]].

This weapon uses the one-handed blade row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
