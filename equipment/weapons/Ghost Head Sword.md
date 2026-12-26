---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, ghost head"
proficiency: "martial"
category: "two-handed"
cost-gp: 80
damage-small: "1d8"
damage-medium: "1d10"
critical: "18-20/x2"
weight-lb: 17
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/heavy-blades]
cards:
  - id: ghost-head-sword
    base: breaks-as-two-handed-blade
    name: "Ghost Head Sword"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/heavy-blades]
    uses: 2
    settable-values: [size, uses]
    weight: 170
    cost: 8000
    die-count: 1
    die-sides: 10
    threat: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-ghost-head-sword
    name: "Weapon Proficiency (Ghost Head Sword)"
    short-name: "Ghost Head Sword"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: ghost-head-sword
---

# Ghost Head Sword

_Martial two-handed melee weapon._ Cost 80 gp; Dmg 1d8 (S), 1d10 (M); Critical 18-20/x2; Weight 17 lb.; Type Slashing. ^stats

(_Gui Tao Dao_): This heavy broadsword has a curved, tapered, single-edged blade with saw teeth on its back edge. It is typically wielded two handed and used to deal powerful, gaping wounds to its targets.
