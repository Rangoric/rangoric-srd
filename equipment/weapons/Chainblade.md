---
srd-type: "weapon"
section: "Equipment"
table-name: "Chainblade"
proficiency: "exotic"
category: "one-handed"
cost-gp: 300
damage-small: "1d6"
damage-medium: "1d8"
critical: "17–20/x2"
weight-lb: 6
damage-type: "Slashing"
special: ["reach"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: chainblade
    base: breaks-as-one-handed-blade
    name: "Chainblade"
    tags: [item, weapon, held, exotic, one-handed, melee, reach, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 60
    cost: 30000
    die-count: 1
    die-sides: 8
    threat: 4
    reach: 10
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-chainblade
    name: "Weapon Proficiency (Chainblade)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: chainblade
---

# Chainblade

_Exotic one-handed melee weapon (reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 17–20/x2
- **Type** Slashing
- **Cost** 300 gp
- **Weight** 6 lb.

^stats

The chainblade has a handle and crosspiece like that of a sword with a 5 to 7 ft. long segmented blade. The segments are joined together by a slotted hinge that allows the blade as a whole to move freely along the thin axis while remain ridged along the flat, giving the weapon a snaky, whiplike motion.
