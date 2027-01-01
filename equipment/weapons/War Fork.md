---
srd-type: "weapon"
section: "Equipment"
table-name: "Fork, war"
proficiency: "martial"
category: "two-handed"
cost-gp: 20
damage-small: "1d10"
damage-medium: "1d12"
critical: "19–20/x2"
weight-lb: 15
damage-type: "Piercing and slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: war-fork
    base: breaks-as-two-handed-hafted
    name: "War Fork"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 150
    cost: 2000
    die-count: 1
    die-sides: 12
    threat: 2
    damage-types: [piercing, slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-war-fork
    name: "Weapon Proficiency (War Fork)"
    short-name: "War Fork"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: war-fork
---

# War Fork

_Martial two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d12 (Small 1d10)
- **Critical** 19–20/x2
- **Type** Piercing and slashing
- **Cost** 20 gp
- **Weight** 15 lb.

^stats

The war fork is a short polearm with two broad parallel sword blades affixed to the end. These blades can be used for stabbing, or they can be swung like an axe. The war fork has a five-foot reach. If readied against charging opponents, it deals double damage.
