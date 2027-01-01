---
srd-type: "weapon"
section: "Equipment"
table-name: "Madu, leather"
proficiency: "exotic"
category: "light"
cost-gp: 40
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: 5
damage-type: "Piercing"
special: ["performance"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: madu-leather
    base: breaks-as-leather-weapon
    name: "Madu, Leather"
    tags: [item, weapon, held, exotic, light-weapon, melee, performance-weapon, weapon-group/close]
    settable-values: [size, uses, nonhumanoid]
    weight: 50
    cost: 4000
    die-count: 1
    die-sides: 4
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-madu-leather
    name: "Weapon Proficiency (Madu, Leather)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: madu-leather
---

# Madu, Leather

_Exotic light melee weapon (performance)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Piercing
- **Cost** 40 gp
- **Weight** 5 lb.

^stats

The madu is a round, light shield with two animal horns—usually from an antelope—extending from opposite sides of the shield. If you are proficient with the madu, you may use it to fight defensively with a –2 penalty instead of the normal –4, and your attack penalty for using [[rangoric-srd/feats/Combat Expertise|Combat Expertise]] improves by +1 (minimum –1 penalty). You cannot hold anything else in the hand that bears a madu. If you are not proficient with the madu, treat it as a [[rangoric-srd/equipment/weapons/Light Spiked Shield|light spiked shield]].

This is the leather madu, which weighs 5 lb.; the [[rangoric-srd/equipment/weapons/Madu, Steel|steel madu]] costs 50 gp and weighs 6 lb.

A madu is a [[rangoric-srd/equipment/Performance (Quality)|performance weapon]].

This weapon counts as made of leather for [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
