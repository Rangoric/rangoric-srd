---
srd-type: "weapon"
section: "Equipment"
table-name: "Waraxe, dwarven"
proficiency: "exotic"
category: "one-handed"
cost-gp: 30
damage-small: "1d8"
damage-medium: "1d10"
critical: "x3"
weight-lb: 8
damage-type: "Slashing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dwarven-waraxe
    base: breaks-as-one-handed-hafted
    name: "Dwarven Waraxe"
    tags: [item, weapon, held, melee, exotic-strength-13, weapon-familiarity/dwarven, weapon-group/axes, weapon-category/one-handed]
    settable-values: [size, uses]
    weight: 80
    cost: 3000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: dwarven-waraxe-one-handed
            name: "One-handed"
            tags: [exotic, one-handed]
            uses: 1
            die-count: 1
            die-sides: 10
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: dwarven-waraxe-two-handed
            name: "Two-handed"
            tags: [martial, two-handed]
            uses: 2
            die-count: 1
            die-sides: 10
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dwarven-waraxe
    name: "Weapon Proficiency (Dwarven Waraxe)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: dwarven-waraxe
---

# Dwarven Waraxe

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x3
- **Type** Slashing
- **Cost** 30 gp
- **Weight** 8 lb.

^stats

A dwarven waraxe is too large to use in one hand without special training; thus, it is an exotic weapon. A Medium character can use a dwarven waraxe two-handed as a martial weapon, or a Large creature can use it one-handed in the same way. A dwarf treats a dwarven waraxe as a martial weapon even when using it in one hand.
