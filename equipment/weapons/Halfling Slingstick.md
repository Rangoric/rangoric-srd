---
srd-type: "weapon"
section: "Equipment"
table-name: "Slingstick, halfling"
proficiency: "exotic"
category: "ranged"
cost-gp: 10
damage-small: "1d4"
damage-medium: "1d4"
critical: "x2"
range-ft: 50
weight-lb: 1
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: halfling-slingstick
    base: breaks-as-projectile-weapon
    name: "Halfling Slingstick"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-familiarity/halfling, weapon-group/thrown]
    settable-values: [size]
    takes-ammunition: [ammunition-kind/crossbow-bolts, ammunition-kind/sling-bullets]
    weight: 10
    cost: 1000
    die-count: 1
    die-sides: 4
    range: 50
    damage-types: [bludgeoning]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-halfling-slingstick
    name: "Weapon Proficiency (Halfling Slingstick)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: halfling-slingstick
---

# Halfling Slingstick

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4
- **Critical** x2
- **Type** Bludgeoning
- **Range** 50 ft.
- **Cost** 10 gp
- **Weight** 1 lb.

^stats

The halfling slingstick is a sturdy but very flexible switch of wood about two to three feet in length that splits into a Y shape at one end. The Y has a leather pocket stretched across it to hold any standard sling bullet. Attached to the opposite end is a one-foot cord that ends in a small loop, into which the barbed back edge of any standard broad headed bolt fits. There are usually leather-wrapped grips near both ends of the slingstick.

The true advantage of the slingstick is its versatility, being able to project sling bullets and crossbow bolts. If the wielder has a sufficient number of attacks, she can easily switch between either forms of ammunition in the same combat round. Also, the whiplike action used to fire the weapon does not require a lot of space, making it a perfect ranged weapon in close-quarters combat.

See also the [[rangoric-srd/equipment/weapons/Halfling Sling Staff|halfling sling staff]], a similar weapon that fires sling bullets and hurls stones.
