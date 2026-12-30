---
srd-type: "feat"
section: "Feats"
prerequisites: "Dodge, Mobility; base attack bonus +7, brawler level 4th, or monk level 4th."
status: draft
pi-review: 2026-11-08
tags: [fighter-bonus]
cards:
  - id: anticipate-dodge # its attack bonus is query-weapon-anticipate-dodge; knowing who has a dodge bonus is the game's
    name: "Anticipate Dodge"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: dodge
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: mobility
        count: 1
        as-of: levels
      - query: query-mobile-opponent-training
        query-params:
          bab: 7
          level: 4
        minimum: 1
        as-of: levels
  - id: query-weapon-anticipate-dodge # the attack bonus against this foe: his dodge bonus, up to 2, while the feat is held
    name: "Anticipate Dodge"
    tags: [query]
    steps:
      - add-opponent-query: query-dodge-bonus
      - at-least: 0
      - at-most: 2
      - multiply-query: query-card-by-id
        query-params:
          id: anticipate-dodge
  - id: query-mobile-opponent-training # 1 or more with base attack bonus `bab`, or brawler or monk level `level`
    name: "Base Attack Bonus, Brawler Level or Monk Level"
    tags: [query]
    params: [bab, level]
    steps:
      - add-query: query-base-attack-bonus-past
        query-params:
          past: $bab
      - add-query: query-brawler-level-past
        query-params:
          past: $level
      - add-query: query-monk-level-past
        query-params:
          past: $level
  - id: query-base-attack-bonus-past # 1 or more once base attack bonus is at least `past`
    name: "Base Attack Bonus Reached"
    tags: [query]
    params: [past]
    steps:
      - add-query: query-base-attack-bonus
      - subtract: $past
      - add: 1
      - at-least: 0
  - id: query-brawler-level-past
    name: "Brawler Level Reached"
    tags: [query]
    params: [past]
    steps:
      - add-query: query-brawler-level
      - subtract: $past
      - add: 1
      - at-least: 0
  - id: query-monk-level-past
    name: "Monk Level Reached"
    tags: [query]
    params: [past]
    steps:
      - add-query: query-monk-level
      - subtract: $past
      - add: 1
      - at-least: 0
---

# Anticipate Dodge

Your knowledge of mobility and your attack prowess allow you to thwart elusive opponents.

**Prerequisites**: [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Mobility|Mobility]]; base attack bonus +7, [[rangoric-srd/classes/Brawler|brawler]] level 4th, or [[rangoric-srd/classes/Monk|monk]] level 4th.

**Benefit**: You automatically know whether a creature you can see has a dodge bonus to its AC. You gain up to a +2 bonus on attack rolls against a target that has a dodge bonus. This bonus cannot exceed the dodge bonus of the creature you attack.
