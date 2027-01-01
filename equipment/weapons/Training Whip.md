---
srd-type: "weapon"
section: "Equipment"
table-name: "Whip, training"
aliases:
  - "Whip, Training"
proficiency: "exotic"
category: "one-handed"
cost-gp: 5
damage-small: "1d2"
damage-medium: "1d3"
critical: "x2"
weight-lb: 2
damage-type: "Slashing"
special: ["disarm", "nonlethal", "reach", "trip"]
status: draft
pi-review: 2026-11-22
tags: [item, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: training-whip
    base: breaks-as-leather-weapon
    name: "Training Whip"
    tags: [item, weapon, held, exotic, one-handed, melee, disarm, nonlethal, reach, reach-adjacent, trip, no-attacks-of-opportunity, whip, weapon-group/flails]
    settable-values: [size, uses]
    weight: 20
    cost: 500
    die-count: 1
    die-sides: 3
    reach: 10
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-training-whip
    name: "Weapon Proficiency (Training Whip)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: training-whip
---

# Training Whip

_Exotic one-handed melee weapon (disarm, nonlethal, reach, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x2
- **Type** Slashing
- **Cost** 5 gp
- **Weight** 2 lb.

^stats

This short lash has a reach of only 10 feet, but is otherwise identical to a normal [[rangoric-srd/equipment/weapons/Whip|whip]]. The wielder gains a +2 circumstance bonus on [[rangoric-srd/skills/Animal Handling|Animal Handling]] checks to push a trained animal and on [[rangoric-srd/skills/Intimidation|Intimidation]] checks made to demoralize any animal as long as the animal is within the whip's reach. When using the whip to demoralize a trained animal, the wielder may choose to fascinate the animal rather than causing it to become shaken for the same duration as the [[rangoric-srd/rules/Special Abilities and Conditions#^shaken|shaken]] condition, but the fascinate effect ends if line of sight between the wielder and the animal is broken.

A training whip is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-disarm|disarm]] weapon.
