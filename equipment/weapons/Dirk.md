---
srd-type: "weapon"
section: "Equipment"
table-name: "Dirk"
proficiency: "simple"
category: "light"
cost-gp: 2
damage-small: "1d3"
damage-medium: "1d4"
critical: "19-20/x2"
weight-lb: 1
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades]
cards:
  - id: dirk
    name: "Dirk"
    tags: [item, weapon, held, simple, light-weapon, melee, weapon-group/light-blades]
    weight: 10
    cost: 200
    die-count: 1
    die-sides: 4
    threat: 2
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dirk
    name: "Weapon Proficiency (Dirk)"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: dirk
---

# Dirk

_Simple light melee weapon._ Cost 2 gp; Dmg 1d3 (S), 1d4 (M); Critical 19-20/x2; Weight 1 lb.; Type Piercing. ^stats

One of the most utilitarian of all weapons, the dirk is the most common weapon of many impoverished areas. It is a single-edged blade twelve to eighteen inches long with a carved handle and no cross guard. In combat, it is normally used in a back-handed grip. A dirk functions as a dagger, except for its size and its ability to be used in the same hand as a targe shield. See the description of the targe in the **Shields** section for special rules.
