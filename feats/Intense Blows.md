---
srd-type: "feat"
section: "Feats"
prerequisites: "Str 13, Power Attack, base attack bonus +6 or fighter level 4th, armor training class feature, proficiency with heavy armor."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, armor-mastery]
kind: "Fighter bonus, armor mastery feat"
summary: "When you are using Power Attack, you gain a +1 bonus to your CMD until the beginning of your next turn. When your base attack bonus reaches +4, and every 4 points thereafter, this bonus increases by another 1."
cssclasses: [srd-card, srd-feat]
cards:
  - id: intense-blows
    name: "Intense Blows"
    tags: [feat, fighter-bonus, armor-mastery, magus-bonus, unique]
    prerequisites:
      - query: query-strength
        minimum: 13
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: power-attack
        count: 1
        as-of: levels
      - query: query-armor-mastery-attack-or-fighter-level
        query-params:
          attack: 6
          fighter: 4
        minimum: 1
        as-of: levels
      - query: query-armor-mastery-training
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: armor-proficiency-heavy
        count: 1
        as-of: levels
    effects:
      - on: CMD
        type: untyped
        magnitude: 1
        conditional-when-query: query-intense-blows
      - on: CMD
        type: untyped
        magnitude: 1
        conditional-when-query: query-intense-blows
        conditional-minimum: 2
      - on: CMD
        type: untyped
        magnitude: 1
        conditional-when-query: query-intense-blows
        conditional-minimum: 3
      - on: CMD
        type: untyped
        magnitude: 1
        conditional-when-query: query-intense-blows
        conditional-minimum: 4
      - on: CMD
        type: untyped
        magnitude: 1
        conditional-when-query: query-intense-blows
        conditional-minimum: 5
      - on: CMD
        type: untyped
        magnitude: 1
        conditional-when-query: query-intense-blows
        conditional-minimum: 6
  - id: query-intense-blows # the bonus to CMD while using Power Attack in heavy armor that armor mastery can use, else 0
    name: "Intense Blows"
    tags: [query]
    steps:
      - count-cards-by-tags: heavy-armor # worn: a heavy load doesn't count, the feat asks for a suit
      - at-most: 1
      - multiply-query: query-armor-mastery-armor
      - multiply-query: query-card-by-id
        query-params:
          id: power-attack-active
      - multiply-query: query-base-attack-bonus-steps
---

# Intense Blows

_Fighter bonus, armor mastery feat_

- **Prerequisites** Str 13, [[rangoric-srd/feats/Power Attack|Power Attack]], base attack bonus +6 or fighter level 4th, [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature, [[rangoric-srd/feats/Armor Proficiency (Heavy)|proficiency with heavy armor]]

Your forceful blows and your armor’s weight make you more difficult to hinder in combat.

**Benefit**: When you are using Power Attack, you gain a +1 bonus to your [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|CMD]] until the beginning of your next turn. When your base attack bonus reaches +4, and every 4 points thereafter, this bonus increases by another 1.
