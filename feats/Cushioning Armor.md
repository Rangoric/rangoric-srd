---
srd-type: "feat"
section: "Feats"
prerequisites: "Armor training class feature, proficiency with medium or heavy armor."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, armor-mastery]
kind: "Fighter bonus, armor mastery feat"
summary: "When you take falling damage, you can direct half of the damage to your armor. This damage ignores the armor’s hardness."
cssclasses: [srd-card, srd-feat]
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
    decks:
      - id: actions
        name: "Actions"
        cards: [falling-land-on-armor]
  - id: query-cushioning-armor # armor mastery's suit, and only medium or heavy
    name: "Cushioning Armor"
    tags: [query]
    steps:
      - add-query: query-light-or-no-armor-worn
      - multiply: -1
      - add: 1
      - multiply-query: query-armor-mastery-armor
  - id: falling-land-on-armor # beside the plain Land: "you can direct half of the damage to your armor"
    base: falling-land
    name: "Land: Half to Armor"
    actor-prerequisites:
      - query: query-falling-dice # a fall that deals damage
        minimum: 1
      - query: query-cushioning-armor
        minimum: 1
    apply:
      - damage: dice
        halve-query: query-falling-halvings-with-one-item
      - damage-item: dice
        item-query: query-armor-worn-cards
        halve-query: query-falling-halvings-with-one-item
        takes-rest: true # the half the faller doesn't take, odd point and all
        ignores-hardness: true
---

# Cushioning Armor

_Fighter bonus, armor mastery feat_

- **Prerequisites** [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature, proficiency with medium or heavy armor

You twist in your armor, allowing it to mitigate your fall.

**Benefit**: When you take falling damage, you can direct half of the damage to your armor. This damage ignores the armor’s hardness.
