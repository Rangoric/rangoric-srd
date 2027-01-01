---
srd-type: "weapon"
section: "Equipment"
table-name: "Claw, fighting"
proficiency: "simple"
category: "one-handed"
cost-gp: 5
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
weight-lb: 2
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: fighting-claw
    base: breaks-as-one-handed-hafted
    name: "Fighting Claw"
    tags: [item, weapon, held, simple, one-handed, melee, weapon-group/close]
    settable-values: [size, uses]
    weight: 20
    cost: 500
    die-count: 1
    die-sides: 6
    multiplier: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-fighting-claw
    name: "Weapon Proficiency (Fighting Claw)"
    short-name: "Fighting Claw"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: fighting-claw
---

# Fighting Claw

_Simple one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x3
- **Type** Piercing
- **Cost** 5 gp
- **Weight** 2 lb.

^stats

A primitive weapon, a fighting claw consists of a long bone rod, sharpened at both ends, with three spikes sticking straight out from the center. It is held in a closed fist with the spikes poking out between the fingers. Assassins often use this weapon to disguise murders as wild beast attacks.
