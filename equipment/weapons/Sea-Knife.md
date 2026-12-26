---
srd-type: "weapon"
section: "Equipment"
table-name: "Sea-knife"
proficiency: "martial"
category: "light"
cost-gp: 8
damage-small: "1d3"
damage-medium: "1d4"
critical: "19-20/x2"
weight-lb: 1
damage-type: "Slashing"
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/light-blades]
cards:
  - id: sea-knife
    base: breaks-as-light-blade
    name: "Sea-Knife"
    tags: [item, weapon, held, martial, light-weapon, melee, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 10
    cost: 800
    die-count: 1
    die-sides: 4
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-sea-knife
    name: "Weapon Proficiency (Sea-Knife)"
    short-name: "Sea-Knife"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: sea-knife
---

# Sea-Knife

_Martial light melee weapon._ Cost 8 gp; Dmg 1d3 (S), 1d4 (M); Critical 19-20/x2; Weight 1 lb.; Type Slashing. ^stats

A sea-knife is a long-handled weapon with a short blade. It is designed to be strapped to the ankle or foot of the wielder, pointing downward and jutting out beyond the wearer's leg. Donning or removing a sea-knife is a full action. The wearer cannot use a leg with a sea-knife strapped to it for walking or running. A sea-knife can be used as a light melee weapon when the wielder is swimming, flying, or [[rangoric-srd/rules/Special Abilities and Conditions#^prone|prone]]. This allows the wielder to use a two-handed weapon, or wield a weapon with one hand and carry a shield, and still make off-hand attacks with the sea-knife. Attacks made with a sea-knife take a –2 circumstance penalty on attack rolls in addition to all other attack penalties.
