---
srd-type: "weapon"
section: "Equipment"
table-name: "Falchion"
proficiency: "martial"
category: "two-handed"
cost-gp: 75
damage-small: "1d6"
damage-medium: "2d4"
critical: "18–20/x2"
weight-lb: 8
damage-type: "Slashing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/heavy-blades]
cards:
  - id: falchion
    base: breaks-as-two-handed-blade
    name: "Falchion"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/heavy-blades]
    uses: 2
    settable-values: [size, uses]
    weight: 80
    cost: 7500
    die-count: 2
    die-sides: 4
    threat: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-falchion
    name: "Weapon Proficiency (Falchion)"
    short-name: "Falchion"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: falchion
---

# Falchion

_Martial two-handed melee weapon._ Cost 75 gp; Dmg 1d6 (S), 2d4 (M); Critical 18–20/x2; Weight 8 lb.; Type Slashing. ^stats

This sword has one curved, sharp edge like a scimitar, with the back edge unsharpened and either flat or slightly curved. Its weight is greater toward the end, making it better for chopping rather than stabbing.
