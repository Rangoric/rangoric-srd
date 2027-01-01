---
srd-type: "weapon"
section: "Equipment"
table-name: "Axe-Hammer"
proficiency: "exotic"
category: "two-handed"
cost-gp: 55
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "x3"
weight-lb: 8
damage-type: "Bludgeoning and slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: axe-hammer
    base: breaks-as-two-handed-hafted
    name: "Axe-Hammer"
    tags: [item, weapon, held, exotic, two-handed, melee, weapon-group/axes, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 80
    cost: 5500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: axe-hammer-first-end
            name: "First end"
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [bludgeoning, slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: axe-hammer-second-end
            name: "Second end"
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [bludgeoning, slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-axe-hammer
    name: "Weapon Proficiency (Axe-Hammer)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: axe-hammer
---

# Axe-Hammer

_Exotic two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d8 (Small 1d6/1d6)
- **Critical** x3
- **Type** Bludgeoning and slashing
- **Cost** 55 gp
- **Weight** 8 lb.

^stats

An exotic weapon, the axe-hammer is long hafted with an axe blade on one side of the head and a blunt hammer surface on the other. Due to the strange balance of the weapon, axe or hammer wielders cannot use it proficiently; special training is required.
