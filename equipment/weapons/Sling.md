---
srd-type: "weapon"
section: "Equipment"
table-name: "Sling"
proficiency: "simple"
category: "ranged"
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
range-ft: 50
weight-lb: 0
damage-type: "Bludgeoning"
ammunition: ["[[rangoric-srd/equipment/weapons/Sling Bullets|Sling Bullets]]", "[[rangoric-srd/equipment/weapons/Spiked Bullets|Spiked Bullets]]", "[[rangoric-srd/equipment/weapons/Sling Shuriken|Sling Shuriken]]", "[[rangoric-srd/equipment/weapons/Stun Stones|Stun Stones]]"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: sling
    base: breaks-as-leather-weapon
    name: "Sling"
    tags: [item, weapon, held, simple, ranged, projectile, weapon-group/thrown]
    settable-values: [size]
    takes-ammunition: ammunition-kind/sling-bullets
    weight: 0
    cost: 0
    die-count: 1
    die-sides: 4
    range: 50
    damage-types: [bludgeoning]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 1
      - id: actions
        name: "Actions"
        cards: [action-load-sling]
  - id: action-load-sling # a move action, and it provokes
    name: "Load"
    tags: [action, provokes]
    action-type: move
    recoil:
      - load-rounds: 1
        prerequisites:
          - query: query-hands-full # the weapon's own hands, nothing else in the other
            maximum: 1
  - id: weapon-proficiency-sling
    name: "Weapon Proficiency (Sling)"
    short-name: "Sling"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: sling
---

# Sling

_Simple ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Bludgeoning
- **Range** 50 ft.
- **Cost** —
- **Weight** 0 lb.

^stats

A sling is little more than a leather cup attached to a pair of strings. Your Strength modifier applies to damage rolls when you use a sling, just as it does for thrown weapons. You can fire, but not load, a sling with one hand. Loading a sling is a move action that requires two hands and provokes attacks of opportunity.

You can hurl ordinary stones with a sling, but stones are not as dense or as round as bullets. Thus, such an attack deals damage as if the weapon were designed for a creature one size category smaller than you and you take a –1 penalty on attack rolls.
