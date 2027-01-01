---
srd-type: "weapon"
section: "Equipment"
table-name: "Sling Staff, halfling"
aliases:
  - "Sling Staff, Halfling"
proficiency: "exotic"
category: "ranged"
cost-gp: 20
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
range-ft: 80
weight-lb: 3
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: halfling-sling-staff
    base: breaks-as-projectile-weapon
    name: "Halfling Sling Staff"
    tags: [item, weapon, held, weapon-familiarity/halfling, weapon-group/thrown]
    uses: 2
    settable-values: [size]
    weight: 30
    cost: 2000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: halfling-sling-staff-sling
            name: "Sling"
            tags: [exotic, ranged, projectile]
            takes-ammunition: ammunition-kind/sling-bullets
            die-count: 1
            die-sides: 8
            multiplier: 3
            range: 80
            damage-types: [bludgeoning]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
          - id: halfling-sling-staff-club
            name: "Club"
            tags: [simple, melee]
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-halfling-sling-staff
    name: "Weapon Proficiency (Halfling Sling Staff)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: halfling-sling-staff
---

# Halfling Sling Staff

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Bludgeoning
- **Range** 80 ft.
- **Cost** 20 gp
- **Weight** 3 lb.

^stats

Made from a specially designed sling attached to a short [[rangoric-srd/equipment/weapons/Club|club]], a halfling sling staff can be used by a proficient wielder to devastating effect. Your Strength modifier applies to damage rolls when you use a halfling sling staff, just as it does for thrown weapons. You can fire, but not load, a halfling sling staff with one hand. Loading a halfling sling staff is a move action that requires two hands and provokes attacks of opportunity.

A halfling sling staff fires bullets. You can hurl ordinary stones with a halfling sling staff, but stones are not as dense or as round as bullets. Thus, such an attack deals damage as if the weapon were designed for a creature one size category smaller than you and you take a –1 penalty on attack rolls.

A halfling sling staff can be used as a simple weapon that deals bludgeoning damage equal to that of a [[rangoric-srd/equipment/weapons/Club|club]] of its size. Halflings treat halfling sling staves as martial weapons.

See also the [[rangoric-srd/equipment/weapons/Halfling Slingstick|halfling slingstick]], a similar weapon that can also fire crossbow bolts.
