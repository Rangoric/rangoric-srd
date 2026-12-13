---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, executioner’s"
proficiency: "martial"
category: "two-handed"
cost-gp: 75
damage-small: "1d10"
damage-medium: "1d12"
critical: "x4"
weight-lb: 18
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades]
cards:
  - id: executioners-sword
    name: "Executioner's Sword"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/heavy-blades]
    uses: 2
    weight: 180
    cost: 7500
    die-count: 1
    die-sides: 12
    multiplier: 4
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-two-handed-damage
  - id: weapon-proficiency-executioners-sword
    name: "Weapon Proficiency (Executioner's Sword)"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: executioners-sword
---

# Executioner's Sword

_Martial two-handed melee weapon._ Cost 75 gp; Dmg 1d10 (S), 1d12 (M); Critical x4; Weight 18 lb.; Type Slashing. ^stats

Although not very practical for combat, the executioner’s sword has a long tradition of service—it is used to behead criminals. These blades are never used for anything but executions by their proper wielders, but some have taken to using beheading swords for more mundane purposes. Using a beheading sword in combat incurs a –4 penalty to attack (cumulative with the penalty for not being proficient with the weapon) due to its strange balance. Executioner’s swords are balanced for chopping from an overhand position, rather than completing complicated combat maneuvers. Anyone with the Martial Weapon proficiency and a Strength score of at least 14 who takes an Exotic Weapon Proficiency in this weapon ignores the –4 penalty for using it.
