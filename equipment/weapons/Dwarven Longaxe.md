---
srd-type: "weapon"
section: "Equipment"
table-name: "Longaxe, dwarven"
aliases:
  - "Longaxe, Dwarven"
proficiency: "exotic"
category: "two-handed"
cost-gp: 50
damage-small: "1d10"
damage-medium: "1d12"
critical: "x3"
weight-lb: 14
damage-type: "Slashing"
special: ["reach"]
status: draft
pi-review: 2026-11-22
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/dwarven-longaxe.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dwarven-longaxe
    base: breaks-as-two-handed-hafted
    name: "Dwarven Longaxe"
    tags: [item, weapon, held, exotic, two-handed, melee, reach, weapon-familiarity/dwarven, weapon-group/axes]
    uses: 2
    settable-values: [size, uses]
    weight: 140
    cost: 5000
    die-count: 1
    die-sides: 12
    multiplier: 3
    reach: 10
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dwarven-longaxe
    name: "Weapon Proficiency (Dwarven Longaxe)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: dwarven-longaxe
---

# Dwarven Longaxe

_Exotic two-handed melee weapon (reach)_

![[rangoric-art/pictures/dwarven-longaxe.png|300]]

- **Damage** 1d12 (Small 1d10)
- **Critical** x3
- **Type** Slashing
- **Cost** 50 gp
- **Weight** 14 lb.

^stats

These ornate and heavy blades are mounted atop a long, steel-shod haft for greater reach. They are rare among cave-dwelling dwarves but common in mountain dwarf clans that commonly feud with giants.
