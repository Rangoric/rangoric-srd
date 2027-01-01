---
srd-type: "weapon"
section: "Equipment"
table-name: "Axe, double-headed"
proficiency: "exotic"
category: "two-handed"
cost-gp: 40
damage-small: "1d8"
damage-medium: "1d10"
critical: "x3"
weight-lb: 15
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-headed-axe
    base: breaks-as-two-handed-hafted
    name: "Double-Headed Axe"
    tags: [item, weapon, held, melee, weapon-group/axes, weapon-category/two-handed]
    uses: 2
    settable-values: [size, uses]
    weight: 150
    cost: 4000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: double-headed-axe-one-handed
            name: "One-handed"
            tags: [exotic, one-handed]
            uses: 1
            die-count: 1
            die-sides: 10
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: double-headed-axe-two-handed
            name: "Two-handed"
            tags: [martial, two-handed]
            uses: 2
            die-count: 1
            die-sides: 10
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-double-headed-axe
    name: "Weapon Proficiency (Double-Headed Axe)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: double-headed-axe
---

# Double-Headed Axe

_Exotic two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x3
- **Type** Slashing
- **Cost** 40 gp
- **Weight** 15 lb.

^stats

This unusual battleaxe has two axe-heads, both oriented in the same direction so that both heads hit with a single strike. A double-headed axe is too awkward to use in one hand without special training; thus it is an exotic weapon. A Medium-size character can use a double-headed axe two-handed as a martial weapon, and a Large creature can use it one-handed in the same way.
