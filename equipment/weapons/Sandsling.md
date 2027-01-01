---
srd-type: "weapon"
section: "Equipment"
table-name: "Sandsling"
proficiency: "simple"
category: "ranged"
cost-gp: 2
range-ft: 15
weight-lb: 1
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: sandsling
    base: breaks-as-projectile-weapon
    name: "Sandsling"
    tags: [item, weapon, held, simple, weapon-group/thrown]
    settable-values: [size]
    weight: 10
    cost: 200
  - id: weapon-proficiency-sandsling
    name: "Weapon Proficiency (Sandsling)"
    short-name: "Sandsling"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: sandsling
---

# Sandsling

_Simple ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Range** 15 ft.
- **Cost** 2 gp
- **Weight** 1 lb.

^stats

The sandsling is a primitive device used to fling sand into an opponent’s face, causing a temporary loss of sight. It consists of two long straps of leather attached to a cylindrical tube filled with sand. One side of the tube has a hinged lid, while the other is sealed shut. When the sling is swung around, one of the leather straps holds the lid closed, keeping the sand in the tube. As soon as this strap is released, the lid opens and the sand shoots out, flying toward the intended target.

The sandsling was invented by desert-dwelling nomadic tribes. It quickly achieved popularity, as its ammunition was readily obtainable. Many adventurers have discovered other creative uses, replacing the sand with various types of ammunition such as _dust of appearance_ or pepper. A hit with sand from a sandsling dazzles the victim for 1d3 rounds, causing a –1 circumstance penalty to all attack rolls, defenses, and skill checks, if the sand also hits its Fortitude (_attack_ +5 vs Fortitude). The weapon has no effect on sightless creatures.

This weapon uses the projectile row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
