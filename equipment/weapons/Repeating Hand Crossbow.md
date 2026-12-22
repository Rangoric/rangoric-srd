---
srd-type: "weapon"
section: "Equipment"
table-name: "Crossbow, repeating hand"
proficiency: "exotic"
category: "ranged"
cost-gp: 350
damage-small: "1d3"
damage-medium: "1d4"
critical: "19-20/x2"
range-ft: 30
weight-lb: 4
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/3-Bolt Clip|3-Bolt Clip]]", "[[rangoric-srd/equipment/weapons/5-Bolt Clip|5-Bolt Clip]]", "[[rangoric-srd/equipment/weapons/10-Bolt Clip|10-Bolt Clip]]"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/crossbows]
cards:
  - id: repeating-hand-crossbow
    base: breaks-as-projectile-weapon
    name: "Repeating Hand Crossbow"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/crossbows]
    settable-values: [size]
    takes-ammunition: ammunition-kind/bolt-clips
    weight: 40
    cost: 35000
    die-count: 1
    die-sides: 4
    threat: 2
    range: 30
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-no-strength-damage
  - id: weapon-proficiency-repeating-hand-crossbow
    name: "Weapon Proficiency (Repeating Hand Crossbow)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: repeating-hand-crossbow
---

# Repeating Hand Crossbow

_Exotic ranged weapon._ Cost 350 gp; Dmg 1d3 (S), 1d4 (M); Critical 19-20/x2; Range Increment 30 ft.; Weight 4 lb.; Type Piercing. ^stats

A repeating hand crossbow looks like a miniature version of its repeating cousin. As long as it holds bolts, the wielder can fire a repeating hand crossbow up to his normal number of attacks without reloading. Loading a repeating hand crossbow with a new clip is a full action that provokes an attack of opportunity.
