---
srd-type: "weapon"
section: "Equipment"
table-name: "Gauntlet, sword"
proficiency: "exotic"
category: "one-handed"
cost-gp: 55
damage-small: "1d4"
damage-medium: "1d6"
critical: "19–20/x2"
weight-lb: 3
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: sword-gauntlet
    base: breaks-as-one-handed-blade
    name: "Sword Gauntlet"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-group/light-blades, weapon-group/close]
    settable-values: [size, uses]
    weight: 30
    cost: 5500
    die-count: 1
    die-sides: 6
    threat: 2
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-sword-gauntlet
    name: "Weapon Proficiency (Sword Gauntlet)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: sword-gauntlet
---

# Sword Gauntlet

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 19–20/x2
- **Type** Piercing
- **Cost** 55 gp
- **Weight** 3 lb.

^stats

A sword gauntlet is a short sword blade attached to the back of a bracer and hand guard with a crosswise grip. The wielder holds the grip for leverage with the blade extending out from the back of the hand. Donning or removing this weapon is a move action (though it is a free action if the wielder has the Quick Draw feat). Sword gauntlets may not be disarmed, but prevent anything else from being held in the hand wielding the blade.
