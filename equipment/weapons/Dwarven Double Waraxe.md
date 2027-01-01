---
srd-type: "weapon"
section: "Equipment"
table-name: "Waraxe, dwarven double"
aliases:
  - "Waraxe, Dwarven Double"
proficiency: "exotic"
category: "one-handed"
cost-gp: 60
damage-small: "1d8"
damage-medium: "1d10"
critical: "x3"
weight-lb: 12
damage-type: "Slashing"
status: draft
pi-review: 2026-11-22
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dwarven-double-waraxe
    base: breaks-as-one-handed-hafted
    name: "Dwarven Double Waraxe"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-familiarity/dwarven, weapon-group/axes]
    settable-values: [size, uses]
    weight: 120
    cost: 6000
    die-count: 1
    die-sides: 10
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dwarven-double-waraxe
    name: "Weapon Proficiency (Dwarven Double Waraxe)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: dwarven-double-waraxe
---

# Dwarven Double Waraxe

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x3
- **Type** Slashing
- **Cost** 60 gp
- **Weight** 12 lb.

^stats

This hefty waraxe is similar to the common [[rangoric-srd/equipment/weapons/Dwarven Waraxe|dwarven waraxe]], but its recurved blade spans forward and back from its head like a deadly butterfly. A dwarven double waraxe grants a +1 bonus on all attack rolls after the first when using [[rangoric-srd/feats/Cleave|Cleave]] or [[rangoric-srd/feats/Great Cleave|Great Cleave]].
