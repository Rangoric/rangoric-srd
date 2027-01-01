---
srd-type: "weapon"
section: "Equipment"
table-name: "Terbutje"
proficiency: "martial"
category: "one-handed"
cost-gp: 5
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
weight-lb: 2
damage-type: "Slashing"
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: terbutje
    base: breaks-as-one-handed-hafted
    name: "Terbutje"
    tags: [item, weapon, held, martial, one-handed, melee, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 500
    die-count: 1
    die-sides: 8
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-terbutje
    name: "Weapon Proficiency (Terbutje)"
    short-name: "Terbutje"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: terbutje
---

# Terbutje

_Martial one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 5 gp
- **Weight** 2 lb.

^stats

This length of tempered wood, also called a macuahuitl, has bits of shark teeth, obsidian, glass, or similar materials studded all along its length.

A terbutje is [[rangoric-srd/equipment/Fragile (Quality)|fragile]].

This weapon uses the one-handed hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
