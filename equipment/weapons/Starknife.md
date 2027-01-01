---
srd-type: "weapon"
section: "Equipment"
table-name: "Starknife"
proficiency: "martial"
category: "light"
cost-gp: 24
damage-small: "1d3"
damage-medium: "1d4"
critical: "x3"
range-ft: 20
weight-lb: 3
damage-type: "Piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/light-blades, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: starknife
    base: breaks-as-light-blade
    name: "Starknife"
    tags: [item, weapon, held, martial, light-weapon, weapon-group/light-blades, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 30
    cost: 2400
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: starknife-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 4
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: starknife-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            multiplier: 3
            range: 20
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-starknife
    name: "Weapon Proficiency (Starknife)"
    short-name: "Starknife"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: starknife
---

# Starknife

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x3
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 24 gp
- **Weight** 3 lb.

^stats

From a central metal ring, four tapering metal blades extend like points on a compass rose. You can stab with a starknife or throw it.
