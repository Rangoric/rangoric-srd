---
srd-type: "weapon"
section: "Equipment"
table-name: "Axe, crushing"
proficiency: "exotic"
category: "two-handed"
cost-gp: 75
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "x3/x2"
weight-lb: 25
damage-type: "Bludgeoning and slashing"
special: ["double"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes, weapon-group/double, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: crushing-axe
    base: breaks-as-two-handed-hafted
    name: "Crushing Axe"
    tags: [item, weapon, held, exotic, two-handed, melee, double, weapon-group/axes, weapon-group/double, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 250
    cost: 7500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: crushing-axe-first-end
            name: "First end"
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [bludgeoning, slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: crushing-axe-second-end
            name: "Second end"
            die-count: 1
            die-sides: 8
            damage-types: [bludgeoning, slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-crushing-axe
    name: "Weapon Proficiency (Crushing Axe)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: crushing-axe
---

# Crushing Axe

_Exotic two-handed melee weapon (double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d8 (Small 1d6/1d6)
- **Critical** x3/x2
- **Type** Bludgeoning and slashing
- **Cost** 75 gp
- **Weight** 25 lb.

^stats

A crushing axe is a double weapon, consisting of strong shaft with a heavy battleaxe blade at one end and a heavy mace head at the other. A crushing axe can be used as a double weapon, incurring all the penalties of fighting with a one-handed weapon and light weapon. A creature using a double weapon in one hand, such as an ogre using a crushing axe ,cannot use it as a double weapon.
