---
srd-type: "weapon"
section: "Equipment"
table-name: "Axe, bloodaxe"
proficiency: "exotic"
category: "two-handed"
cost-gp: 50
damage-small: "1d12"
damage-medium: "2d8"
critical: "x3"
weight-lb: 20
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes]
cards:
  - id: bloodaxe
    base: breaks-as-two-handed-hafted
    name: "Bloodaxe"
    tags: [item, weapon, held, exotic, two-handed, melee, weapon-group/axes]
    uses: 2
    settable-values: [size, uses]
    weight: 200
    cost: 5000
    die-count: 2
    die-sides: 8
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Familiar
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-larger-two-handed
  - id: weapon-proficiency-bloodaxe
    name: "Weapon Proficiency (Bloodaxe)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: bloodaxe
---

# Bloodaxe

_Exotic two-handed melee weapon._ Cost 50 gp; Dmg 1d12 (S), 2d8 (M); Critical x3; Weight 20 lb.; Type Slashing. ^stats

A bloodaxe is a massive double-bladed battleaxe that is too large for a Medium-size creature to use with two hands without special training; thus, it is an exotic weapon. Medium creatures cannot use a bloodaxe one-handed at all. A large creature can use the axe with two hands as a martial weapon, or it could use the bloodaxe with one hand, but would be assessed the standard –4 non-proficiency penalty to its attack rolls. A Large creature with the Exotic Weapon Proficiency feat can use the bloodaxe in one hand without penalty. The weapon gets its name from its ability to cut most human-sized creatures in half with one swing.
