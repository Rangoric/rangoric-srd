---
srd-type: "weapon"
section: "Equipment"
table-name: "Taiaha"
proficiency: "exotic"
category: "one-handed"
cost-gp: 10
damage-small: "1d8/1d4"
damage-medium: "1d10/1d6"
critical: "x2/x3"
weight-lb: 8
damage-type: "Bludgeoning or piercing"
special: ["double"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/double, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: taiaha
    base: breaks-as-one-handed-hafted
    name: "Taiaha"
    tags: [item, weapon, held, one-handed, melee, weapon-group/double, weapon-group/hammers]
    settable-values: [size, uses]
    weight: 80
    cost: 1000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: taiaha-first-end
            name: "First end"
            tags: [exotic, double]
            die-count: 1
            die-sides: 10
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: taiaha-second-end
            name: "Second end"
            tags: [exotic, double]
            die-count: 1
            die-sides: 6
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: taiaha-martial
            name: "Martial"
            tags: [martial]
            die-count: 1
            die-sides: 8
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-taiaha
    name: "Weapon Proficiency (Taiaha)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: taiaha
---

# Taiaha

_Exotic one-handed melee weapon (double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10/1d6 (Small 1d8/1d4)
- **Critical** x2/x3
- **Type** Bludgeoning or piercing
- **Cost** 10 gp
- **Weight** 8 lb.

^stats

A taiaha is a long, heavy stick, club-shaped at one end and tipped with a wooden or metal spear point at the other. You wield it with a combination of solid strikes with the club and fending motions with the spear. A taiaha can be wielded as a martial weapon that deals 1d8/×2 bludgeoning damage.
