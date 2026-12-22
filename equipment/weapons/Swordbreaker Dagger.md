---
srd-type: "weapon"
section: "Equipment"
table-name: "Swordbreaker Dagger"
proficiency: "exotic"
category: "light"
cost-gp: 10
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: 3
damage-type: "Slashing"
special: ["disarm"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/light-blades]
cards:
  - id: swordbreaker-dagger
    base: breaks-as-light-blade
    name: "Swordbreaker Dagger"
    tags: [item, weapon, held, exotic, light-weapon, melee, disarm, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 30
    cost: 1000
    die-count: 1
    die-sides: 4
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-swordbreaker-dagger
    name: "Weapon Proficiency (Swordbreaker Dagger)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: swordbreaker-dagger
---

# Swordbreaker Dagger

_Exotic light melee weapon (disarm)._ Cost 10 gp; Dmg 1d3 (S), 1d4 (M); Critical x2; Weight 3 lb.; Type Slashing. ^stats

You can use this dagger to [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] or [[rangoric-srd/combat/Combat Maneuvers#Sunder|sunder]] enemy blades by catching them in the grooves on the back of the blade and using your weapon as a lever. If you are proficient with this weapon, add +4 on your [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] or [[rangoric-srd/combat/Combat Maneuvers#Sunder|sunder]] attempts against bladed weapons.
