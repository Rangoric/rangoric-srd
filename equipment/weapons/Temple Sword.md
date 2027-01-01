---
srd-type: "weapon"
section: "Equipment"
table-name: "Temple Sword"
proficiency: "exotic"
category: "one-handed"
cost-gp: 30
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
weight-lb: 3
damage-type: "Slashing"
special: ["monk", "trip"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/heavy-blades, weapon-group/monk]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: temple-sword
    base: breaks-as-one-handed-blade
    name: "Temple Sword"
    tags: [item, weapon, held, exotic, one-handed, melee, monk, trip, weapon-group/heavy-blades, weapon-group/monk]
    settable-values: [size, uses]
    weight: 30
    cost: 3000
    die-count: 1
    die-sides: 8
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-temple-sword
    name: "Weapon Proficiency (Temple Sword)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: temple-sword
---

# Temple Sword

_Exotic one-handed melee weapon (monk, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 30 gp
- **Weight** 3 lb.

^stats

Heavy blades typically used by guardians of religious sites, temple swords have distinctive crescent-shaped blades, appearing as an amalgam of a sickle and sword. Many have holes drilled into the blade or places on the pommel where charms, bells, or other holy trinkets might be attached. Monks are proficient with the temple sword.

A temple sword is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-trip|trip]] weapon. A temple sword is a special [[rangoric-srd/classes/Monk|monk]] weapon.
