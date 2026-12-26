---
srd-type: "weapon"
section: "Equipment"
table-name: "Cudgel, monk’s"
proficiency: "martial"
category: "two-handed"
cost-gp: 12
damage-small: "2d3"
damage-medium: "2d4"
critical: "x2"
weight-lb: 13
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/hammers, weapon-group/monk]
cards:
  - id: monks-cudgel
    base: breaks-as-two-handed-hafted
    name: "Monk's Cudgel"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/hammers, weapon-group/monk]
    uses: 2
    settable-values: [size, uses]
    weight: 130
    cost: 1200
    die-count: 2
    die-sides: 4
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-monks-cudgel
    name: "Weapon Proficiency (Monk's Cudgel)"
    short-name: "Monk's Cudgel"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: monks-cudgel
---

# Monk's Cudgel

_Martial two-handed melee weapon._ Cost 12 gp; Dmg 2d3 (S), 2d4 (M); Critical x2; Weight 13 lb.; Type Bludgeoning. ^stats

(_Chan Zhang_): Originating in monasteries, the monk’s cudgel features a long, sturdy shaft, topped with a large cagelike bludgeoning head made of metal bars. All monks are automatically proficient in the use of this weapon.
