---
srd-type: "weapon"
section: "Equipment"
table-name: "Shang Gou"
proficiency: "martial"
category: "light"
cost-gp: 6
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: 1
damage-type: "Slashing"
special: ["disarm", "trip", "monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: shang-gou
    base: breaks-as-light-blade
    name: "Shang Gou"
    tags: [item, weapon, held, martial, light-weapon, melee, disarm, trip, monk, weapon-group/monk]
    settable-values: [size, uses]
    weight: 10
    cost: 600
    die-count: 1
    die-sides: 4
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-shang-gou
    name: "Weapon Proficiency (Shang Gou)"
    short-name: "Shang Gou"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: shang-gou
---

# Shang Gou

_Martial light melee weapon (disarm, trip, monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Slashing
- **Cost** 6 gp
- **Weight** 1 lb.

^stats

Forged in pairs, these solid metal blades end in curved hooks, while the hand guards are hammered into outward-facing spiked crescents. Both the crescent and the tip of the hilt are sharpened for combat. They can be wielded as single weapons or with two-weapon fighting styles. A single shang gou is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-disarm|disarm]] weapon. A pair of shang gou can also be formed into a single one-handed weapon, which can be used to make [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] attacks; if you are tripped during your own trip attempt, you can drop it to avoid being tripped.

A shang gou is a special [[rangoric-srd/classes/Monk|monk]] weapon.

This weapon uses the light blade row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
