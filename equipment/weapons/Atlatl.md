---
srd-type: "weapon"
section: "Equipment"
table-name: "Atlatl"
proficiency: "martial"
category: "ranged"
cost-gp: 2
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
range-ft: 50
weight-lb: 2
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Atlatl Dart|Atlatl Dart]]"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/thrown]
cards:
  - id: atlatl
    base: breaks-as-projectile-weapon
    name: "Atlatl"
    tags: [item, weapon, held, martial, ranged, projectile, weapon-group/thrown]
    settable-values: [size]
    takes-ammunition: ammunition-kind/atlatl-darts
    weight: 20
    cost: 200
    die-count: 1
    die-sides: 6
    range: 50
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-atlatl
    name: "Weapon Proficiency (Atlatl)"
    short-name: "Atlatl"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: atlatl
---

# Atlatl

_Martial ranged weapon._ Cost 2 gp; Dmg 1d4 (S), 1d6 (M); Critical x2; Range Increment 50 ft.; Weight 2 lb.; Type Piercing. ^stats

An atlatl is a thin piece of wood or antler used as a lever to hurl a specially fitted [[rangoric-srd/equipment/weapons/Atlatl Dart|dart]]. An atlatl gives much greater range to a dart, but must be loaded like a projectile weapon. Your Strength modifier applies to damage rolls when you use an atlatl, just as it does for thrown weapons. You can fire—but not load—an atlatl with one hand. Loading an atlatl is a move action that requires two hands and provokes attacks of opportunity. The [[rangoric-srd/feats/Rapid Reload|Rapid Reload]] feat can be taken for atlatls, allowing you to load a dart as a free action.
