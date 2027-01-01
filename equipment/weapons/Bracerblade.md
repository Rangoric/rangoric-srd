---
srd-type: "weapon"
section: "Equipment"
table-name: "Bracerblade"
proficiency: "exotic"
category: "one-handed"
cost-gp: 20
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: 4
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: bracerblade
    base: breaks-as-one-handed-blade
    name: "Bracerblade"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-group/light-blades, weapon-group/close]
    settable-values: [size, uses]
    weight: 40
    cost: 2000
    die-count: 1
    die-sides: 4
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-bracerblade
    name: "Weapon Proficiency (Bracerblade)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: bracerblade
---

# Bracerblade

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Slashing
- **Cost** 20 gp
- **Weight** 4 lb.

^stats

This appears to be a standard leather or metal brace with a scythe-like or axe-like blade fixed along the length of the bracer. A bracerblade can be used either as a weapon or defensively as a light shield. If two are used as weapons in the same round, you suffer all penalties for using a two-weapon fighting style.
