---
srd-type: "weapon"
section: "Equipment"
table-name: "Halberd, horse"
proficiency: "exotic"
category: "one-handed"
cost-gp: 5
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 2
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/pole-arms]
cards:
  - id: horse-halberd
    base: breaks-as-one-handed-hafted
    name: "Horse Halberd"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-group/pole-arms]
    settable-values: [size, uses]
    weight: 20
    cost: 500
    die-count: 1
    die-sides: 6
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-horse-halberd
    name: "Weapon Proficiency (Horse Halberd)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: horse-halberd
---

# Horse Halberd

_Exotic one-handed melee weapon._ Cost 5 gp; Dmg 1d4 (S), 1d6 (M); Critical x2; Weight 2 lb.; Type Piercing. ^stats

(_Ma Ji_): The horse halberd is a strange framework of sharpened wooden rods that form a tonfa-like device that is strapped to the user’s arm, and therefore cannot be disarmed. Horse halberds are always used in pairs.
