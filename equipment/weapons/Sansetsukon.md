---
srd-type: "weapon"
section: "Equipment"
table-name: "Sansetsukon"
proficiency: "martial"
category: "two-handed"
cost-gp: 8
damage-small: "1d8"
damage-medium: "1d10"
critical: "19–20/x2"
weight-lb: 3
damage-type: "Bludgeoning"
special: ["blocking", "disarm", "monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/flails, weapon-group/monk, eastern]
cards:
  - id: sansetsukon
    base: breaks-as-two-handed-hafted
    name: "Sansetsukon"
    tags: [item, weapon, held, martial, two-handed, melee, blocking, disarm, monk, weapon-group/flails, weapon-group/monk]
    uses: 2
    settable-values: [size, uses]
    weight: 30
    cost: 800
    die-count: 1
    die-sides: 10
    threat: 2
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-sansetsukon
    name: "Weapon Proficiency (Sansetsukon)"
    short-name: "Sansetsukon"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: sansetsukon
---

# Sansetsukon

_Martial two-handed melee weapon (blocking, disarm, monk)._ Cost 8 gp; Dmg 1d8 (S), 1d10 (M); Critical 19–20/x2; Weight 3 lb.; Type Bludgeoning. ^stats

This staff is broken into three 2-foot-long segments that have been chained back together, allowing the wielder greater flexibility, and allows the weapon to be swung rapidly to create a defensive block.

A sansetsukon is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-blocking|blocking]] weapon. A sansetsukon is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-disarm|disarm]] weapon. A sansetsukon is a special [[rangoric-srd/classes/Monk|monk]] weapon.
