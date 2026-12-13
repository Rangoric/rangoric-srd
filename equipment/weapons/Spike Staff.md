---
srd-type: "weapon"
section: "Equipment"
table-name: "Staff, spike"
proficiency: "simple"
category: "two-handed"
cost-gp: 20
damage-small: "1d4/1d4"
damage-medium: "1d6/1d6"
critical: "x2"
weight-lb: 6
damage-type: "Bludgeoning"
special: ["double"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/double, weapon-group/hammers]
cards:
  - id: spike-staff
    name: "Spike Staff"
    tags: [item, weapon, held, simple, two-handed, melee, double, weapon-group/double, weapon-group/hammers]
    uses: 2
    weight: 60
    cost: 2000
    decks:
      - id: attacks
        name: Attacks
        cards:
          - id: spike-staff-first-end
            name: "First end"
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-two-handed-damage
          - id: spike-staff-second-end
            name: "Second end"
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-two-handed-damage
  - id: weapon-proficiency-spike-staff
    name: "Weapon Proficiency (Spike Staff)"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: spike-staff
---

# Spike Staff

_Simple two-handed melee weapon (double)._ Cost 20 gp; Dmg 1d4/1d4 (S), 1d6/1d6 (M); Critical x2; Weight 6 lb.; Type Bludgeoning. ^stats

This staff is a combination between a quarterstaff and crowbar. It has the length of a quarterstaff and the same traits, such as being a double weapon. The top and bottom of the staff differ from the traditional one by coming to a point and being made of heavy iron. This has two unusual effects. The staff is treated as a masterwork quarterstaff for combat purposes, granting a +1 attack bonus. It also is specifically designed to lever things open and fit into one of the ends into cracks in walls for the purpose of breaking holes in them. This grants the wielder a +5 bonus against the break DCs of all types of wood, masonry, and stone walls.
