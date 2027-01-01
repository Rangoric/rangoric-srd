---
srd-type: "weapon"
section: "Equipment"
table-name: "Greatclub"
proficiency: "martial"
category: "two-handed"
cost-gp: 5
damage-small: "1d8"
damage-medium: "1d10"
critical: "x2"
weight-lb: 8
damage-type: "Bludgeoning"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/hammers]
image: "[[rangoric-art/pictures/greatclub.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: greatclub
    base: breaks-as-two-handed-hafted
    name: "Greatclub"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 80
    cost: 500
    die-count: 1
    die-sides: 10
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-greatclub
    name: "Weapon Proficiency (Greatclub)"
    short-name: "Greatclub"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: greatclub
---

# Greatclub

_Martial two-handed melee weapon_

![[rangoric-art/pictures/greatclub.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 5 gp
- **Weight** 8 lb.

^stats

This larger, bulkier version of the common club is heavy enough that you can’t wield it with one hand. It may be ornate and carved, reinforced with metal, or a simple branch from a tree. Like simple clubs, greatclubs have many names, such as cudgels, bludgeons, shillelaghs, and more.
