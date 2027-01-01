---
srd-type: "weapon"
section: "Equipment"
table-name: "Urumi"
proficiency: "exotic"
category: "one-handed"
cost-gp: 30
damage-small: "1d6"
damage-medium: "1d8"
critical: "18–20/x2"
weight-lb: 6
damage-type: "Slashing"
special: ["distracting", "monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/flails, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: urumi
    base: breaks-as-one-handed-blade
    name: "Urumi"
    tags: [item, weapon, held, exotic, one-handed, melee, distracting, monk, weapon-group/flails, weapon-group/monk]
    settable-values: [size, uses]
    weight: 60
    cost: 3000
    die-count: 1
    die-sides: 8
    threat: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-urumi
    name: "Weapon Proficiency (Urumi)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: urumi
---

# Urumi

_Exotic one-handed melee weapon (distracting, monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 18–20/x2
- **Type** Slashing
- **Cost** 30 gp
- **Weight** 6 lb.

^stats

Commonly known as a whip sword, this deadly weapon is fashioned from one to four 5-foot-long, razor-sharp blades of flexible steel. The weapon is wielded by whipping the blades at one's opponent. The coiled blade is fine and flexible enough to be worn as a belt.

An urumi is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-distracting|distracting]] weapon. An urumi is a special [[rangoric-srd/classes/Monk|monk]] weapon.

This weapon uses the one-handed blade row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
