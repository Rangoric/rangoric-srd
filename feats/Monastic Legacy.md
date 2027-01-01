---
srd-type: "feat"
section: "Feats"
prerequisites: "Still mind class feature, Improved Unarmed Strike."
status: draft
pi-review: 2026-11-08
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "Add half the levels you have in classes other than monk to your monk level to determine your effective monk level for your base unarmed strike damage."
cssclasses: [srd-card, srd-feat]
cards:
  - id: monastic-legacy
    name: "Monastic Legacy"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: monk-still-mind
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: improved-unarmed-strike
        count: 1
        as-of: levels
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 6
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
      - on: Base Damage
        die-count: 1
        die-sides: 8
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 4
      - on: Base Damage
        die-count: 1
        die-sides: 10
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 8
      - on: Base Damage
        die-count: 2
        die-sides: 6
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 12
      - on: Base Damage
        die-count: 2
        die-sides: 8
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 16
      - on: Base Damage
        die-count: 2
        die-sides: 10
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 20
  - id: query-monastic-legacy-other-levels # character level - monk level - the oracle levels Martial Discipline counts - the ninja levels Unarmed Combat Mastery counts
    name: "Monastic Legacy Other Levels"
    tags: [query]
    steps:
      - add-query: query-character-level
      - subtract-query: query-monk-level
      - subtract-query: query-martial-discipline-levels
      - subtract-query: query-unarmed-combat-mastery-ninja-levels
  - id: query-monastic-legacy-levels # half the other levels while Monastic Legacy is held, rounded down, else 0
    name: "Monastic Legacy Levels"
    tags: [query]
    steps:
      - count-cards-by-template: monastic-legacy
      - multiply-query: query-monastic-legacy-other-levels
      - divide: 2
---

# Monastic Legacy

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/classes/Monk#^monk-still-mind|Still mind]] class feature, [[rangoric-srd/feats/Improved Unarmed Strike|Improved Unarmed Strike]]

Your formal unarmed training continues to bolster your training in other areas.

**Benefit**: Add half the levels you have in classes other than monk to your monk level to determine your effective monk level for your base [[rangoric-srd/classes/Monk#^monk-unarmed-strike|unarmed strike]] damage. This feat does not make levels in classes other than monk count toward any other monk class features.
