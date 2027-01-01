---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 13, base attack bonus +11 or fighter level 8th, armor training class feature, proficiency with light armor."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, armor-mastery]
kind: "Fighter bonus, armor mastery feat"
summary: "You add your armor’s enhancement bonus as a bonus on your initiative checks."
cssclasses: [srd-card, srd-feat]
cards:
  - id: sprightly-armor
    name: "Sprightly Armor"
    tags: [feat, fighter-bonus, armor-mastery, magus-bonus, unique]
    prerequisites:
      - query: query-dexterity
        minimum: 13
        as-of: levels
      - query: query-armor-mastery-attack-or-fighter-level
        query-params:
          attack: 11
          fighter: 8
        minimum: 1
        as-of: levels
      - query: query-armor-mastery-training
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: armor-proficiency-light
        count: 1
        as-of: levels
  - id: query-sprightly-armor-initiative # the armor's enhancement bonus, in light armor armor mastery can use
    name: "Sprightly Armor"
    tags: [query]
    steps:
      - add-value: Armor
        best-of: [enhancement]
      - multiply-query: query-light-or-no-armor-worn
      - multiply-query: query-armor-mastery-armor
      - multiply-query: query-card-by-id
        query-params:
          id: sprightly-armor
---

# Sprightly Armor

_Fighter bonus, armor mastery feat_

- **Prerequisites** Dex 13, base attack bonus +11 or fighter level 8th, [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature, [[rangoric-srd/feats/Armor Proficiency (Light)|proficiency with light armor]]

You make the most of your armor’s magical capabilities.

**Benefit**: You add your armor’s enhancement bonus as a bonus on your initiative checks.
