---
srd-type: "weapon"
section: "Equipment"
table-name: "Knuckle axe"
proficiency: "exotic"
category: "light"
cost-gp: 9
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
weight-lb: 2
damage-type: "Slashing"
special: ["monk", "performance"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: knuckle-axe
    base: breaks-as-light-metal-hafted
    name: "Knuckle Axe"
    tags: [item, weapon, worn-on-hand, exotic, light-weapon, melee, monk, performance-weapon, weapon-group/axes]
    settable-values: [size]
    weight: 20
    cost: 900
    die-count: 1
    die-sides: 6
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Attack Barred # "hold, but not wield"
        type: base
        magnitude: 1
        for-query: query-weapon-in-knuckled-hand
    decks:
      - id: glove-hand
        name: "Hand"
        capacity:
          - tag: hand-full
            value: 1
  - id: weapon-proficiency-knuckle-axe
    name: "Weapon Proficiency (Knuckle Axe)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: knuckle-axe
---

# Knuckle Axe

_Exotic light melee weapon (monk, performance)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x3
- **Type** Slashing
- **Cost** 9 gp
- **Weight** 2 lb.

^stats

Knuckle axes, usually used in pairs, resemble axe blades mounted on brass knuckles. You may hold, but not wield, a weapon or other object in a hand wearing a knuckle axe. Unlike when wearing brass knuckles, you cannot use a hand wearing a knuckle axe for spellcasting.

A knuckle axe is a special [[rangoric-srd/classes/Monk|monk]] weapon and a [[rangoric-srd/equipment/Performance (Quality)|performance weapon]].

This weapon uses the light metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
