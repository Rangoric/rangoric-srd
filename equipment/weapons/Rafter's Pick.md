---
srd-type: "weapon"
section: "Equipment"
table-name: "Pick, rafter’s-unextended"
proficiency: "martial"
category: "one-handed"
cost-gp: 250
damage-small: "1d3"
damage-medium: "1d4"
critical: "x4"
weight-lb: 8
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: rafters-pick
    base: breaks-as-one-handed-hafted
    name: "Rafter's Pick"
    tags: [item, weapon, held, martial, one-handed, melee, weapon-group/axes]
    settable-values: [size, uses]
    weight: 80
    cost: 25000
    die-count: 1
    die-sides: 4
    multiplier: 4
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-rafters-pick
    name: "Weapon Proficiency (Rafter's Pick)"
    short-name: "Rafter's Pick"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: rafters-pick
---

# Rafter's Pick

_Martial one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x4
- **Type** Piercing
- **Cost** 250 gp
- **Weight** 8 lb.

^stats

This weapon’s primary function is as a tool useful for climbing and exploring. In its normal form, it resembles a small pick or ice axe and can be used either for climbing or for digging through soft earth and rockfalls.

Twisting the handle allows the haft to telescope up to nine feet in length. This lengthened form is set with small handholds, allowing the rafter’s pick to be used as either a polearm, or to give the wielder a leg up over an obstacle. Twisting the haft in the opposite direction allows the shaft to retract. Extending or retracting the hilt is a standard action. In either form, this item affords a +2 circumstance bonus on all [[rangoric-srd/skills/Athletics|Athletics]] checks, particularly on slippery inclined surfaces or over barriers.
