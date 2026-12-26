---
srd-type: "weapon"
section: "Equipment"
table-name: "Jutte"
proficiency: "martial"
category: "light"
cost-gp: 8
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 1
damage-type: "Bludgeoning"
special: ["disarm", "monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/monk, eastern]
cards:
  - id: jutte
    base: breaks-as-light-hafted
    name: "Jutte"
    tags: [item, weapon, held, martial, light-weapon, melee, disarm, monk, weapon-group/monk]
    settable-values: [size, uses]
    weight: 10
    cost: 800
    die-count: 1
    die-sides: 6
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-jutte
    name: "Weapon Proficiency (Jutte)"
    short-name: "Jutte"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: jutte
---

# Jutte

_Martial light melee weapon (disarm, monk)._ Cost 8 gp; Dmg 1d4 (S), 1d6 (M); Critical x2; Weight 1 lb.; Type Bludgeoning. ^stats

This batonlike weapon is fitted with a metal hook that can be used to block and pin an opponent's weapon. Some variations are tipped with a sharpened metal spike or blade.

A jutte is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-disarm|disarm]] weapon. A jutte is a special [[rangoric-srd/classes/Monk|monk]] weapon.
