---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, executioner’s"
proficiency: "exotic"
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
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: executioners-sword
    base: breaks-as-two-handed-blade
    name: "Executioner's Sword"
    tags: [item, weapon, held, exotic, two-handed, melee, weapon-group/heavy-blades]
    uses: 2
    settable-values: [size, uses]
    weight: 180
    cost: 7500
    die-count: 1
    die-sides: 12
    multiplier: 4
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-executioners-sword
    name: "Weapon Proficiency (Executioner's Sword)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: executioners-sword
---

# Executioner's Sword

_Exotic two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d12 (Small 1d10)
- **Critical** x4
- **Type** Slashing
- **Cost** 75 gp
- **Weight** 18 lb.

^stats

Although not very practical for combat, the executioner’s sword has a long tradition of service—it is used to behead criminals. These blades are never used for anything but executions by their proper wielders, but some have taken to using beheading swords for more mundane purposes. Executioner’s swords are balanced for chopping from an overhand position, rather than completing complicated combat maneuvers.
