---
srd-type: "weapon"
section: "Equipment"
table-name: "Spear, double-headed"
proficiency: "exotic"
category: "two-handed"
cost-gp: 5
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "x3"
range-ft: 20
weight-lb: 6
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/spears, weapon-group/thrown]
cards:
  - id: double-headed-spear
    base: breaks-as-two-handed-hafted
    name: "Double-Headed Spear"
    tags: [item, weapon, held, exotic, two-handed, double, weapon-group/spears, weapon-group/thrown]
    uses: 2
    settable-values: [size, uses]
    weight: 60
    cost: 500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: double-headed-spear-first-end-melee
            name: "First end, melee"
            tags: [melee]
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: double-headed-spear-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 8
            multiplier: 3
            range: 20
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
          - id: double-headed-spear-second-end-melee
            name: "Second end, melee"
            tags: [melee]
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-double-headed-spear
    name: "Weapon Proficiency (Double-Headed Spear)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: double-headed-spear
---

# Double-Headed Spear

_Exotic two-handed melee weapon._ Cost 5 gp; Dmg 1d6/1d6 (S), 1d8/1d8 (M); Critical x3; Range Increment 20 ft.; Weight 6 lb.; Type Piercing. ^stats

(_Shuang Tou Qiang_): A common martial artist’s weapon, the double-headed spear has a spearhead at each end of the shaft. A double-headed spear is a double weapon, and when used as such, incurs all the normal attack penalties associated with fighting with two weapons (although the off-hand weapon is considered light). A creature using a double-headed spear in one hand cannot use it as a double weapon. A double-headed spear may also be thrown effectively.
