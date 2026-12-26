---
srd-type: "weapon"
section: "Equipment"
table-name: "Flail, heavy"
proficiency: "martial"
category: "two-handed"
cost-gp: 15
damage-small: "1d8"
damage-medium: "1d10"
critical: "19–20/x2"
weight-lb: 10
damage-type: "Bludgeoning"
special: ["disarm", "trip"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/flails]
cards:
  - id: heavy-flail
    base: breaks-as-two-handed-hafted
    name: "Heavy Flail"
    tags: [item, weapon, held, martial, two-handed, melee, disarm, trip, weapon-group/flails]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 1500
    die-count: 1
    die-sides: 10
    threat: 2
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-heavy-flail
    name: "Weapon Proficiency (Heavy Flail)"
    short-name: "Heavy Flail"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: heavy-flail
---

# Heavy Flail

_Martial two-handed melee weapon (disarm, trip)._ Cost 15 gp; Dmg 1d8 (S), 1d10 (M); Critical 19–20/x2; Weight 10 lb.; Type Bludgeoning. ^stats

Similar to a light flail, a heavy flail has a larger metal ball and a longer handle. With a flail, you get a +2 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm an enemy.

You can also use this weapon to make trip attacks. If you are tripped during your own trip attempt, you can drop the flail to avoid being tripped.
