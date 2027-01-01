---
srd-type: "weapon"
section: "Equipment"
table-name: "Cleaver, heavy"
proficiency: "martial"
category: "two-handed"
cost-gp: 35
damage-small: "1d8"
damage-medium: "1d10"
critical: "18–20/x2"
weight-lb: 20
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: heavy-cleaver
    base: breaks-as-two-handed-hafted
    name: "Heavy Cleaver"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/axes]
    uses: 2
    settable-values: [size, uses]
    weight: 200
    cost: 3500
    die-count: 1
    die-sides: 10
    threat: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-heavy-cleaver
    name: "Weapon Proficiency (Heavy Cleaver)"
    short-name: "Heavy Cleaver"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: heavy-cleaver
---

# Heavy Cleaver

_Martial two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** 18–20/x2
- **Type** Slashing
- **Cost** 35 gp
- **Weight** 20 lb.

^stats

This weapon is the favorite weapon of the [[rangoric-srd/monsters/Nightling|nightling]]. It consists of a long, straight, heavy, single-edged blade, and has a long hilt designed for two hands. This weapon is wielded more like an axe than a sword.
