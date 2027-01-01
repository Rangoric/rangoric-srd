---
srd-type: "weapon"
section: "Equipment"
table-name: "Ring, snake"
proficiency: "exotic"
category: "one-handed"
cost-gp: 14
damage-small: "1d4"
damage-medium: "1d4"
critical: "19–20/x2"
weight-lb: 2
damage-type: "Piercing or slashing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: snake-ring
    base: breaks-as-one-handed-blade
    name: "Snake Ring"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 1400
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: snake-ring-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 4
            threat: 2
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: snake-ring-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 4
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-snake-ring
    name: "Weapon Proficiency (Snake Ring)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: snake-ring
---

# Snake Ring

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4
- **Critical** 19–20/x2
- **Type** Piercing or slashing
- **Cost** 14 gp
- **Weight** 2 lb.

^stats

(_She Huan_): A one-foot diameter sharpened ring used in melee, the snake ring is much like the wind and fire wheel, but has a wavy-shaped stabbing blade projecting horizontally from each side of the ring’s base. Snake rings are normally used in pairs.
