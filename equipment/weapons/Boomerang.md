---
srd-type: "weapon"
section: "Equipment"
table-name: "Boomerang"
proficiency: "exotic"
category: "ranged"
cost-gp: 3
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
range-ft: 30
weight-lb: 3
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: boomerang
    base: breaks-as-light-hafted
    name: "Boomerang"
    tags: [item, weapon, held, exotic, ranged, thrown, weapon-group/thrown]
    settable-values: [size]
    weight: 30
    cost: 300
    die-count: 1
    die-sides: 6
    range: 30
    damage-types: [bludgeoning]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-boomerang
    name: "Weapon Proficiency (Boomerang)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: boomerang
---

# Boomerang

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Range** 30 ft.
- **Cost** 3 gp
- **Weight** 3 lb.

^stats

The boomerang is primarily a hunting tool, but it is not uncommon for these versatile thrown weapons to be carried into battle. A boomerang is made of wood and is flat, with a long haft, a pronounced forward curve, and a sharp backward bend at the head. A thrown boomerang does not fly in a returning path; returning boomerangs are solely recreational.

This weapon uses the light hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
