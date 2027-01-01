---
srd-type: "weapon"
section: "Equipment"
table-name: "Dagger, ribbon"
proficiency: "exotic"
category: "light"
cost-gp: 1
damage-small: "1d2"
damage-medium: "1d3"
critical: "x2"
range-ft: 20
weight-lb: 2
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: ribbon-dagger
    base: breaks-as-light-blade
    name: "Ribbon Dagger"
    tags: [item, weapon, held, exotic, light-weapon, weapon-group/light-blades, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 20
    cost: 100
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: ribbon-dagger-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: ribbon-dagger-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 3
            range: 20
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-ribbon-dagger
    name: "Weapon Proficiency (Ribbon Dagger)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: ribbon-dagger
---

# Ribbon Dagger

_Exotic light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x2
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 1 gp
- **Weight** 2 lb.

^stats

Ribbon daggers consist of a small flat blade and a series of ribbons or strings for the handle. The user spins the weapon much like a sling. The benefit of these weapons is in concealment. Because the blade is so small, it can be placed on or in clothing, leaving only brightly colored ribbons showing. This weapon is used mostly by entertainers who want that extra protection, but they can also be worn as a fashion statement in long hair.
