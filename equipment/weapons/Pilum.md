---
srd-type: "weapon"
section: "Equipment"
table-name: "Pilum"
proficiency: "martial"
category: "ranged"
cost-gp: 5
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
range-ft: 20
weight-lb: 4
damage-type: "Piercing"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/spears, weapon-group/thrown]
cards:
  - id: pilum
    name: "Pilum"
    tags: [item, weapon, held, martial, ranged, thrown, destroyed-on-hit, weapon-group/spears, weapon-group/thrown] # a thrown pilum that hits its target is destroyed
    settable-values: [size]
    weight: 40
    cost: 500
    die-count: 1
    die-sides: 8
    range: 20
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-pilum
    name: "Weapon Proficiency (Pilum)"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: pilum
---

# Pilum

_Martial ranged weapon._ Cost 5 gp; Dmg 1d6 (S), 1d8 (M); Critical x2; Range Increment 20 ft.; Weight 4 lb.; Type Piercing. ^stats

The tip of this heavy [[rangoric-srd/equipment/weapons/Javelin|javelin]] is designed to break off and embed itself into a shield once it hits. Like ammunition, a thrown pilum that hits its target is destroyed. If you hit a shield-using opponent with a pilum, he loses the AC bonuses from that shield until he takes a standard action to pry the remnants of the pilum from his shield.

See also the [[rangoric-srd/equipment/weapons/Pilam|pilam]], a similar javelin with a barbed spearhead.
