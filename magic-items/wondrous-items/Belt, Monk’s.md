---
srd-type: "magic-item"
section: "Magic Items"
aura: "Moderate transmutation"
caster-level: 10
prerequisites: "Craft Wondrous Item, righteous might or transformation"
price: "13,000 gp"
weight: "1 lb"
status: draft
pi-review: scanned 2026-10-15
tags: [item, wondrous-item, waist, belt]
cards:
  - id: monks-belt
    name: "Monk's Belt"
    tags: [item, magic-item, waist]
    weight: 10
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 6
        for: unarmed-strike
        conditional-when-query: query-monks-robe-monk-level
      - on: Base Damage
        die-count: 1
        die-sides: 8
        for: unarmed-strike
        conditional-when-query: query-monks-robe-monk-level
        conditional-minimum: 4
      - on: Base Damage
        die-count: 1
        die-sides: 10
        for: unarmed-strike
        conditional-when-query: query-monks-robe-monk-level
        conditional-minimum: 8
      - on: Base Damage
        die-count: 2
        die-sides: 6
        for: unarmed-strike
        conditional-when-query: query-monks-robe-monk-level
        conditional-minimum: 12
      - on: Base Damage
        die-count: 2
        die-sides: 8
        for: unarmed-strike
        conditional-when-query: query-monks-robe-monk-level
        conditional-minimum: 16
      - on: Base Damage
        die-count: 2
        die-sides: 10
        for: unarmed-strike
        conditional-when-query: query-monks-robe-monk-level
        conditional-minimum: 20
      - on: Base Damage
        die-count: 1
        die-sides: 8
        for: brass-knuckles
        conditional-when-query: query-monk-level
      - on: Base Damage
        die-count: 1
        die-sides: 10
        for: brass-knuckles
        conditional-when-query: query-monk-level
        conditional-minimum: 3
      - on: Base Damage
        die-count: 2
        die-sides: 6
        for: brass-knuckles
        conditional-when-query: query-monk-level
        conditional-minimum: 7
      - on: Base Damage
        die-count: 2
        die-sides: 8
        for: brass-knuckles
        conditional-when-query: query-monk-level
        conditional-minimum: 11
      - on: Base Damage
        die-count: 2
        die-sides: 10
        for: brass-knuckles
        conditional-when-query: query-monk-level
        conditional-minimum: 15
---

# Belt, Monk’s

This simple rope belt, when wrapped around a character’s waist, confers great ability in unarmed combat. The wearer’s AC and unarmed damage is treated as a monk of five levels higher. If donned by a character with the Stunning Fist feat, the belt lets her make one additional stunning attack per day. If the character is not a monk, she gains the AC and unarmed damage of a 5th-level monk. This AC bonus functions just like the monk’s AC bonus.

Moderate transmutation; CL 10th; Craft Wondrous Item, righteous might or transformation; Price 13,000 gp; Weight 1 lb.
