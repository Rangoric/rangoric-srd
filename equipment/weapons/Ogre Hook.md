---
srd-type: "weapon"
section: "Equipment"
table-name: "Ogre Hook"
proficiency: "martial"
category: "two-handed"
cost-gp: 24
damage-small: "1d8"
damage-medium: "1d10"
critical: "x3"
weight-lb: 10
damage-type: "Piercing"
special: ["trip"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: ogre-hook
    base: breaks-as-two-handed-hafted
    name: "Ogre Hook"
    tags: [item, weapon, held, martial, two-handed, melee, trip, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 2400
    die-count: 1
    die-sides: 10
    multiplier: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-ogre-hook
    name: "Weapon Proficiency (Ogre Hook)"
    short-name: "Ogre Hook"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: ogre-hook
---

# Ogre Hook

_Martial two-handed melee weapon (trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x3
- **Type** Piercing
- **Cost** 24 gp
- **Weight** 10 lb.

^stats

This large crook of sharpened metal makes it easy to trip and catch fleeing opponents. Invented by ogres, most ogre hooks are Large and crudely fashioned—often from metal torn from previous victims' weapons and armor. Despite their poor workmanship, the rarity and peril involved in getting ogre hooks make such items quite valuable.

An ogre hook is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-trip|trip]] weapon.
