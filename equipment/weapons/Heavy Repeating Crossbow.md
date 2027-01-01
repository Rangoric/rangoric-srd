---
srd-type: "weapon"
section: "Equipment"
table-name: "Crossbow, repeating heavy"
proficiency: "exotic"
category: "ranged"
cost-gp: 400
damage-small: "1d8"
damage-medium: "1d10"
critical: "19–20/x2"
range-ft: 120
weight-lb: 12
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Repeating Crossbow Bolts|Repeating Crossbow Bolts]]"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/crossbows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: heavy-repeating-crossbow
    base: breaks-as-projectile-weapon
    name: "Heavy Repeating Crossbow"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/crossbows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/crossbow-bolts
    weight: 120
    cost: 40000
    die-count: 1
    die-sides: 10
    threat: 2
    range: 120
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-no-strength-damage
  - id: weapon-proficiency-heavy-repeating-crossbow
    name: "Weapon Proficiency (Heavy Repeating Crossbow)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: heavy-repeating-crossbow
---

# Heavy Repeating Crossbow

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** 19–20/x2
- **Type** Piercing
- **Range** 120 ft.
- **Cost** 400 gp
- **Weight** 12 lb.

^stats

The repeating crossbow (whether heavy or light) holds 5 crossbow bolts. As long as it holds bolts, you can reload it by pulling the reloading lever (a free action). Loading a new case of 5 bolts is a full action that provokes attacks of opportunity.

You can fire a repeating crossbow with one hand or fire a repeating crossbow in each hand in the same manner as you would a normal crossbow of the same size. However, you must fire the weapon with two hands in order to use the reloading lever, and you must use two hands to load a new case of bolts.
