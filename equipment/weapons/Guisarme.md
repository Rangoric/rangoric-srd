---
srd-type: "weapon"
section: "Equipment"
table-name: "Guisarme"
proficiency: "martial"
category: "two-handed"
cost-gp: 9
damage-small: "1d6"
damage-medium: "2d4"
critical: "x3"
weight-lb: 12
damage-type: "Slashing"
special: ["reach", "trip"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: guisarme
    base: breaks-as-two-handed-hafted
    name: "Guisarme"
    tags: [item, weapon, held, martial, two-handed, melee, reach, trip, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 120
    cost: 900
    die-count: 2
    die-sides: 4
    multiplier: 3
    reach: 10
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-guisarme
    name: "Weapon Proficiency (Guisarme)"
    short-name: "Guisarme"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: guisarme
---

# Guisarme

_Martial two-handed melee weapon (reach, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d4 (Small 1d6)
- **Critical** x3
- **Type** Slashing
- **Cost** 9 gp
- **Weight** 12 lb.

^stats

A guisarme is an 8-foot-long shaft with a blade and a hook mounted at the tip. A guisarme has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe.

You can also use it to make trip attacks. If you are tripped during your own trip attempt, you can drop the guisarme to avoid being tripped.
