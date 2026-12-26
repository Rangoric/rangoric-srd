---
srd-type: "weapon"
section: "Equipment"
table-name: "Greatsword, weighted"
proficiency: "martial"
category: "two-handed"
cost-gp: 80
damage-small: "1d12"
damage-medium: "2d8"
critical: "18-20/x2"
weight-lb: 12
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades]
cards:
  - id: weighted-greatsword
    base: breaks-as-two-handed-blade
    name: "Weighted Greatsword"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/heavy-blades]
    uses: 2
    settable-values: [size, uses]
    weight: 120
    cost: 8000
    die-count: 2
    die-sides: 8
    threat: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-weighted-greatsword
    name: "Weapon Proficiency (Weighted Greatsword)"
    short-name: "Weighted Greatsword"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: weighted-greatsword
---

# Weighted Greatsword

_Martial two-handed melee weapon._ Cost 80 gp; Dmg 1d12 (S), 2d8 (M); Critical 18-20/x2; Weight 12 lb.; Type Slashing. ^stats

This greatsword is a single-edged blade with a weight just over halfway up the length of the blade, attached to its back. The sword is weighted to such a finely balanced degree that it has no adverse effect on the wielder, however the extra weight allows the weapon more effective cutting power.
