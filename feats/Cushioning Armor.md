---
srd-type: "feat"
section: "Feats"
prerequisites: "Armor training class feature, proficiency with medium or heavy armor."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, armor-mastery]
cards:
  - id: cushioning-armor
    name: "Cushioning Armor"
    tags: [feat, fighter-bonus, armor-mastery, magus-bonus, unique]
    prerequisites:
      - query: query-armor-mastery-training
        minimum: 1
        as-of: levels
      - query: query-either-card-by-id
        query-params:
          first: armor-proficiency-medium
          second: armor-proficiency-heavy
        minimum: 1
        as-of: levels
    on: Falling Halvings # half the damage directed to the armor
    type: untyped
    magnitude: 1
    conditional-when-query: query-cushioning-armor
  - id: query-cushioning-armor # armor mastery's suit, and only medium or heavy
    name: "Cushioning Armor"
    tags: [query]
    steps:
      - add-query: query-light-or-no-armor-worn
      - multiply: -1
      - add: 1
      - multiply-query: query-armor-mastery-armor
---

# Cushioning Armor

You twist in your armor, allowing it to mitigate your fall.

**Prerequisites**: [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature, proficiency with medium or heavy armor.

**Benefit**: When you take falling damage, you can direct half of the damage to your armor. This damage ignores the armor’s hardness.
