---
srd-type: "weapon"
section: "Equipment"
table-name: "Crossbow, triple-threat"
proficiency: "exotic"
category: "ranged"
cost-gp: 80
damage-small: "1d8"
damage-medium: "1d10"
critical: "19–20/x2"
range-ft: 100
weight-lb: 15
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Triple-Threat Crossbow Bolts|Triple-Threat Crossbow Bolts]]"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/crossbows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: triple-threat-crossbow
    base: breaks-as-projectile-weapon
    name: "Triple-Threat Crossbow"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/crossbows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/crossbow-bolts
    weight: 150
    cost: 8000
    die-count: 1
    die-sides: 10
    threat: 2
    range: 100
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-no-strength-damage
  - id: weapon-proficiency-triple-threat-crossbow
    name: "Weapon Proficiency (Triple-Threat Crossbow)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: triple-threat-crossbow
---

# Triple-Threat Crossbow

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** 19–20/x2
- **Type** Piercing
- **Range** 100 ft.
- **Cost** 80 gp
- **Weight** 15 lb.

^stats

This is a rare heavy crossbow with an extra wide stock. Three heavy bolt grooves run down the length of the stock with an especially wide string release at its base. This allows for up to three bolts to be fired at once. The wielder must make three separate attack rolls—one for each bolt—and all bolts must be fired simultaneously at the same target.

The crossbow is rather bulky and requires two hands to fire as well as load it. Because of its size, small-sized creatures, regardless of strength, must level the weapon upon a sturdy base of some sort, effectively bracing it so that it may be aimed properly. Fully loading the weapon is a full action and provokes an attack of opportunity.
