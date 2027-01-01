---
srd-type: "weapon"
section: "Equipment"
table-name: "Javelin, star-bite"
proficiency: "simple"
category: "ranged"
cost-gp: 310
damage-small: "2d4"
damage-medium: "2d6"
critical: "19–20/x3"
range-ft: 20
weight-lb: 3
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/spears]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: star-bite-javelin
    base: breaks-as-one-handed-hafted
    name: "Star-Bite Javelin"
    tags: [item, weapon, held, simple, ranged, thrown, weapon-group/spears]
    settable-values: [size]
    weight: 30
    cost: 1000
    fixed-cost: 30000 # masterwork, the same at any size
    die-count: 2
    die-sides: 6
    threat: 2
    multiplier: 3
    range: 20
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-star-bite-javelin
    name: "Weapon Proficiency (Star-Bite Javelin)"
    short-name: "Star-Bite Javelin"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: star-bite-javelin
---

# Star-Bite Javelin

_Simple ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d6 (Small 2d4)
- **Critical** 19–20/x3
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 310 gp
- **Weight** 3 lb.

^stats

This is a masterwork javelin whose head hides a tension-cocked mechanism that drives barbs or blades out of the head of the weapon when it strikes a target. It also contains a poison reservoir that is revealed when the haft is twisted, allowing poison to be added. The shaft is screwed back onto the head.

The impact of the weapon striking a target triggers the mechanism that forces the barbs or jagged blades out into the target’s flesh, releasing the poison. In addition, the blades lock in place inflicting 2d4 points of damage if pulled from the wound, or 1d4 points if surgically removed with a successful [[rangoric-srd/skills/Medicine|Medicine]] check (DC 15).

This weapon uses the one-handed hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
