---
srd-type: "weapon"
section: "Equipment"
table-name: "Bill"
proficiency: "martial"
category: "two-handed"
cost-gp: 11
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 11
damage-type: "Slashing"
special: ["blocking", "brace", "disarm", "reach"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: bill
    base: breaks-as-two-handed-hafted
    name: "Bill"
    tags: [item, weapon, held, martial, two-handed, melee, blocking, brace, disarm, reach, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 110
    cost: 1100
    die-count: 1
    die-sides: 8
    multiplier: 3
    reach: 10
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-bill
    name: "Weapon Proficiency (Bill)"
    short-name: "Bill"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: bill
---

# Bill

_Martial two-handed melee weapon (blocking, brace, disarm, reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Slashing
- **Cost** 11 gp
- **Weight** 11 lb.

^stats

The blade of this polearm is a curved or hooked chopping blade with a spiked projection on the back of the blade. The spike is commonly used to block and parry. A mounted opponent hit by a bill takes a –1 penalty on his [[rangoric-srd/skills/Animal Handling|Animal Handling]] check to stay mounted.

A bill has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe. A bill is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-brace|brace]] weapon. A bill is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-blocking|blocking]] weapon. A bill is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-disarm|disarm]] weapon.
