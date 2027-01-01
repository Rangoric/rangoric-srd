---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, seven-branched"
aliases:
  - "Sword, Seven-Branched"
proficiency: "exotic"
category: "two-handed"
cost-gp: 50
damage-small: "1d8"
damage-medium: "1d10"
critical: "x3"
weight-lb: 7
damage-type: "Slashing"
special: ["disarm", "monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/heavy-blades, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: seven-branched-sword
    base: breaks-as-two-handed-blade
    name: "Seven-Branched Sword"
    tags: [item, weapon, held, exotic, two-handed, melee, disarm, monk, weapon-group/heavy-blades, weapon-group/monk]
    uses: 2
    settable-values: [size, uses]
    weight: 70
    cost: 5000
    die-count: 1
    die-sides: 10
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-seven-branched-sword
    name: "Weapon Proficiency (Seven-Branched Sword)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: seven-branched-sword
---

# Seven-Branched Sword

_Exotic two-handed melee weapon (disarm, monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x3
- **Type** Slashing
- **Cost** 50 gp
- **Weight** 7 lb.

^stats

This unusual sword has a straight 2-foot-long blade with six shorter L-shaped blades protruding, three on each side in a staggered pattern. The shorter blades can be used to snag opponents' clothing or armor, or can target weapons in order to [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] them. To snag armor or clothing, the attacker makes a [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] attempt. If successful, the victim doesn't fall prone, but instead is snagged and stumbles forward, leaving the victim [[rangoric-srd/rules/Special Abilities and Conditions#^flat-footed|flat-footed]] for the remainder of the round.

A seven-branched sword is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-disarm|disarm]] weapon. A seven-branched sword is a special [[rangoric-srd/classes/Monk|monk]] weapon.
