---
srd-type: "weapon"
section: "Equipment"
table-name: "Hooked Lance"
proficiency: "martial"
category: "two-handed"
cost-gp: 3
damage-small: "1d6"
damage-medium: "1d8"
critical: "x4"
weight-lb: 10
damage-type: "Piercing"
special: ["reach", "trip"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/pole-arms, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: hooked-lance
    base: breaks-as-two-handed-hafted
    name: "Hooked Lance"
    tags: [item, weapon, held, martial, two-handed, melee, reach, trip, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 300
    die-count: 1
    die-sides: 8
    multiplier: 4
    reach: 10
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-hooked-lance
    name: "Weapon Proficiency (Hooked Lance)"
    short-name: "Hooked Lance"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: hooked-lance
---

# Hooked Lance

_Martial two-handed melee weapon (reach, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x4
- **Type** Piercing
- **Cost** 3 gp
- **Weight** 10 lb.

^stats

This slender, 10-foot-long polearm has an added hook protruding from the head that is used to snag the clothing and armor of opponents.

A hooked lance has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe. You can make [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] attacks with a hooked lance. If you are tripped during your own trip attempt, you can drop it to avoid being tripped.
