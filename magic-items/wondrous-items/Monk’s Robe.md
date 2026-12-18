---
srd-type: "magic-item"
section: "Magic Items"
aura: "Moderate transmutation"
caster-level: 10
prerequisites: "Craft Wondrous Item, righteous might or transformation"
price: "13,000 gp"
weight: "1 lb"
status: draft
pi-review: 2026-11-09
tags: [item, wondrous-item, body]
cards:
  - id: monks-robe
    name: "Monk's Robe"
    tags: [item, magic-item, body]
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
  - id: query-monks-robe-monk-level # the monk level a monk's robe or belt gives: 5, plus the wearer's counted levels if she has monk (or brawler) levels
    name: "Monk's Robe Monk Level"
    tags: [query]
    steps:
      - add-query: query-monk-level
      - add-query: query-brawler-level
      - at-most: 1
      - multiply-query: query-monks-robe-wearer-levels
      - add: 5
  - id: query-monks-robe-wearer-levels # monk + brawler levels, Martial Discipline's oracle levels, Unarmed Combat Mastery's ninja levels - 4, Monastic Legacy's half of the rest
    name: "Monk's Robe Wearer Levels"
    tags: [query]
    steps:
      - count-cards-by-template: monastic-legacy
      - multiply-query: query-monks-robe-legacy-levels
      - divide: 2
      - add-query: query-monk-level
      - add-query: query-brawler-level
      - add-query: query-martial-discipline-levels
      - add-query: query-unarmed-combat-mastery-levels
  - id: query-monks-robe-legacy-levels # the levels Monastic Legacy halves, less brawler levels (the robe counts those in full)
    name: "Monk's Robe Legacy Levels"
    tags: [query]
    steps:
      - add-query: query-monastic-legacy-other-levels
      - subtract-query: query-brawler-level
---

# Monk’s Robe

When worn, this simple brown robe confers great ability in unarmed combat. If the wearer has levels in [[rangoric-srd/classes/Monk|monk]], her AC and unarmed damage are treated as a monk of 5 levels higher. If donned by a character with the [[rangoric-srd/feats/Stunning Fist|Stunning Fist]] feat, the robe lets her make one additional stunning attack per day. If the character is not a monk, she gains the AC and unarmed damage of a 5th-level monk (although she does not add her Wisdom bonus to her AC). This AC bonus functions just like the [[rangoric-srd/classes/Monk#^monk-ac-bonus|monk’s AC bonus]].

Moderate transmutation; CL 10th; [[rangoric-srd/feats/Craft Wondrous Item|Craft Wondrous Item]], _[[rangoric-srd/spells/Righteous Might|righteous might]]_ or _[[rangoric-srd/spells/Transformation|transformation]]_; Price 13,000 gp; Weight 1 lb.
