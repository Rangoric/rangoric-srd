---
srd-type: "weapon"
section: "Equipment"
table-name: "Pick, rafter’s-extended"
proficiency: "martial"
category: "two-handed"
cost-gp: 250
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 8
damage-type: "Piercing"
special: ["reach"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes, weapon-group/pole-arms]
cards:
  - id: extended-rafters-pick
    base: breaks-as-two-handed-hafted
    name: "Extended Rafter's Pick"
    tags: [item, weapon, held, martial, two-handed, melee, reach, weapon-group/axes, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 80
    cost: 25000
    die-count: 1
    die-sides: 8
    multiplier: 3
    reach: 10
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-extended-rafters-pick
    name: "Weapon Proficiency (Extended Rafter's Pick)"
    short-name: "Extended Rafter's Pick"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: extended-rafters-pick
---

# Extended Rafter's Pick

_Martial two-handed melee weapon (reach)._ Cost 250 gp; Dmg 1d6 (S), 1d8 (M); Critical x3; Weight 8 lb.; Type Piercing. ^stats

This weapon’s primary function is as a tool useful for climbing and exploring. In its normal form, it resembles a small pick or ice axe and can be used either for climbing or for digging through soft earth and rockfalls.

Twisting the handle allows the haft to telescope up to nine feet in length. This lengthened form is set with small handholds, allowing the rafter’s pick to be used as either a polearm, or to give the wielder a leg up over an obstacle. Twisting the haft in the opposite direction allows the shaft to retract. Extending or retracting the hilt is a standard action. In either form, this item affords a +2 circumstance bonus on all [[rangoric-srd/skills/Athletics|Athletics]] checks, particularly on slippery inclined surfaces or over barriers.
