---
srd-type: "weapon"
section: "Equipment"
table-name: "Piercer, emei"
proficiency: "exotic"
category: "light"
cost-gp: 2
damage-small: "1d2"
damage-medium: "1d3"
critical: "x3"
weight-lb: 0.5
damage-type: "Piercing"
special: ["monk"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/light-blades, weapon-group/monk]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: emei-piercer
    base: breaks-as-light-blade
    name: "Emei Piercer"
    tags: [item, weapon, held, exotic, light-weapon, melee, finesse, monk, weapon-group/light-blades, weapon-group/monk]
    settable-values: [size, uses]
    weight: 5
    cost: 200
    die-count: 1
    die-sides: 3
    multiplier: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-emei-piercer
    name: "Weapon Proficiency (Emei Piercer)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: emei-piercer
---

# Emei Piercer

_Exotic light melee weapon (monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x3
- **Type** Piercing
- **Cost** 2 gp
- **Weight** 1/2 lb.

^stats

(_Emei Ci_): The emei piercer is a foot-long slender metal rod, sharpened at both ends with an adjustable ring affixed to its midpoint. The ring is worn on the index finger, allowing the rod to be gripped comfortably for stabbing attacks, with no chance of the weapon being dropped or disarmed. Emei piercers are nearly always used in pairs. The Weapon Finesse feat can be applied to add one’s Dexterity modifier instead of one’s Strength modifier to attack rolls.

This weapon is used to augment unarmed martial techniques. It consists of an 8- to 10-inch-long, dual-pointed steel spike set on swivels and mounted on a ring, so that it can be spun around at high speeds when slipped over the wielder’s ring finger. The ring prevents the wielder from being disarmed and turns unarmed strikes into piercing attacks.

An emei piercer is a special [[rangoric-srd/classes/Monk|monk]] weapon.
