---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, rang blade"
proficiency: "exotic"
category: "one-handed"
cost-gp: 120
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
range-ft: 30
weight-lb: 2
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: rang-blade
    base: breaks-as-one-handed-blade
    name: "Rang Blade"
    tags: [item, weapon, held, exotic, one-handed, weapon-group/heavy-blades, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 20
    cost: 12000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: rang-blade-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 8
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: rang-blade-thrown
            name: "Thrown"
            tags: [ranged, thrown, returns-to-hand, sticks-on-critical] # it flies like a boomerang and returns to the wielder's hand, unless a critical hit sticks it in the foe
            die-count: 1
            die-sides: 8
            threat: 2
            range: 30
            damage-types: [slashing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-rang-blade
    name: "Weapon Proficiency (Rang Blade)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: rang-blade
---

# Rang Blade

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x2
- **Type** Slashing
- **Range** 30 ft.
- **Cost** 120 gp
- **Weight** 2 lb.

^stats

This delicately balanced, single-edged sword is designed both for use as a melee weapon and for ranged attacks. A rang blade has a long handle and two air fins, one on the tang and one at the base of the blade, just above the hilt. When thrown at an opponent, a rang blade flies like a [[rangoric-srd/equipment/weapons/Boomerang|boomerang]] and returns to the wielder’s hand. A rang blade can do damage to an opponent without alter-ing its flight path, although if it scores a critical hit on a foe, it sticks in his body and does not return.

A rang blade takes time to sail out and return, and thereafter can only be thrown once in a single round. However, an individual proficient in the weapon, having a base attack bonus of +6 or higher, possessing an Intelligence score of 12 or greater, and spends a second exotic weapon proficiency feat on the weapon, can adjust the path of the blade to strike at more than one foe in a single throw. Treat such attempts as if they were separate attack rolls. A character may strike as many foes in a throw as he has attacks in the round. However, a single opponent cannot be struck more than twice in a single throw.

A rang blade enchanted with the _weightless_ quality has its range increment increased to 50 ft. Warriors that are serious about their rang blades often seek out magical _scabbards of return_ for them.
