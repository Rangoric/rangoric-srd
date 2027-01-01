---
srd-type: "feat"
section: "Feats"
prerequisites: "Dodge, Mobility; base attack bonus +7, brawler level 4th, or monk level 4th."
status: draft
pi-review: 2026-11-08
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You automatically know whether a creature you can see has a dodge bonus to its AC. You gain up to a +2 bonus on attack rolls against a target that has a dodge bonus. This bonus cannot exceed the dodge bonus of the creature you attack."
cssclasses: [srd-card, srd-feat]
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
      - add-query: query-base-attack-bonus-reached
        query-params:
          past: $bab
      - add-query: query-monk-level-reached
        query-params:
          past: $level
  - id: query-base-attack-bonus-reached # 1 or more once base attack bonus is at least `past`
    name: "Base Attack Bonus Reached"
    tags: [query]
    params: [past]
    steps:
      - add-query: query-base-attack-bonus
      - subtract: $past
      - add: 1
      - at-least: 0
  - id: query-monk-level-reached # monk and brawler levels together, as Martial Training counts them for feats
    name: "Monk Level Reached"
    tags: [query]
    params: [past]
    steps:
      - add-query: query-monk-level
      - add-query: query-brawler-level
      - subtract: $past
      - add: 1
      - at-least: 0
---

# Anticipate Dodge

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Mobility|Mobility]]; base attack bonus +7, [[rangoric-srd/classes/Brawler|brawler]] level 4th, or [[rangoric-srd/classes/Monk|monk]] level 4th

Your knowledge of mobility and your attack prowess allow you to thwart elusive opponents.

**Benefit**: You automatically know whether a creature you can see has a dodge bonus to its AC. You gain up to a +2 bonus on attack rolls against a target that has a dodge bonus. This bonus cannot exceed the dodge bonus of the creature you attack.
