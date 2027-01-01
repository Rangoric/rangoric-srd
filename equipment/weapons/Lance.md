---
srd-type: "weapon"
section: "Equipment"
table-name: "Lance"
proficiency: "martial"
category: "two-handed"
cost-gp: 10
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 10
damage-type: "Piercing"
special: ["reach"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/spears]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: lance
    base: breaks-as-two-handed-hafted
    name: "Lance"
    tags: [item, weapon, held, martial, two-handed, melee, reach, weapon-group/spears]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 1000
    die-count: 1
    die-sides: 8
    multiplier: 3
    reach: 10
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-lance
    name: "Weapon Proficiency (Lance)"
    short-name: "Lance"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: lance
---

# Lance

_Martial two-handed melee weapon (reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Cost** 10 gp
- **Weight** 10 lb.

^stats

A lance deals double damage when used from the back of a charging mount. It has reach, so you can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe.

While mounted, you can wield a lance with one hand.
