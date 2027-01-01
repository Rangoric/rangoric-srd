---
srd-type: "weapon"
section: "Equipment"
table-name: "Scorpion whip"
proficiency: "exotic"
category: "light"
cost-gp: 5
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: 3
damage-type: "Slashing"
special: ["performance"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: scorpion-whip
    base: breaks-as-leather-weapon
    name: "Scorpion Whip"
    tags: [item, weapon, held, exotic, light-weapon, melee, performance-weapon, weapon-group/flails]
    settable-values: [size, uses]
    weight: 30
    cost: 500
    die-count: 1
    die-sides: 4
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-scorpion-whip
    name: "Weapon Proficiency (Scorpion Whip)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: scorpion-whip
---

# Scorpion Whip

_Exotic light melee weapon (performance)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Slashing
- **Cost** 5 gp
- **Weight** 3 lb.

^stats

This whip has a series of razor-sharp blades and fangs inset along its tip. It deals lethal damage, even to creatures with armor bonuses. If you are proficient with whips, you can use a scorpion whip as a [[rangoric-srd/equipment/weapons/Whip|whip]].

A scorpion whip is a [[rangoric-srd/equipment/Performance (Quality)|performance weapon]].
