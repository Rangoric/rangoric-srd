---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus, base attack bonus +6 or fighter level 4th."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
kind: "Fighter bonus, shield mastery feat"
summary: "When you fall 10 or more feet, you can direct half of the falling damage you would take to your shield. This damage ignores the shield’s hardness."
cssclasses: [srd-card, srd-feat]
cards:
  - id: cushioning-shield
    name: "Cushioning Shield"
    tags: [feat, fighter-bonus, magus-bonus, shield-mastery, unique]
    prerequisites:
      - query: query-shield-mastery-focus
        minimum: 1
        as-of: levels
      - query: query-shield-mastery-attack-or-fighter-level
        query-params:
          attack: 6
          fighter: 4
        minimum: 1
        as-of: levels
    decks:
      - id: actions
        name: "Actions"
        cards: [falling-land-on-shield, falling-land-on-armor-and-shield]
  - id: falling-land-on-shield # beside the plain Land: "you can direct half of the falling damage you would take to your shield"
    base: falling-land
    name: "Land: Half to Shield"
    actor-prerequisites:
      - query: query-falling-dice # a fall that deals damage
        minimum: 1
      - query: query-shield-mastery-shield
        minimum: 1
    apply:
      - damage: dice
        halve-query: query-falling-halvings-with-one-item
      - damage-item: dice
        item-query: query-shields-wielded-cards
        halve-query: query-falling-halvings-with-one-item
        takes-rest: true # the half the faller doesn't take, odd point and all
        ignores-hardness: true
  - id: falling-land-on-armor-and-shield # with Cushioning Armor too: the shield takes half of what the armor leaves
    base: falling-land-on-shield
    name: "Land: Half to Armor, Half the Rest to Shield"
    actor-prerequisites:
      - query: query-falling-dice
        minimum: 1
      - query: query-shield-mastery-shield
        minimum: 1
      - query: query-card-by-id
        query-params:
          id: cushioning-armor
        minimum: 1
      - query: query-cushioning-armor
        minimum: 1
    apply:
      - damage: dice
        halve-query: query-falling-halvings-with-two-items
      - damage-item: dice
        item-query: query-armor-worn-cards
        halve-query: query-falling-halvings-with-one-item
        takes-rest: true # the half the faller doesn't take, odd point and all
        ignores-hardness: true
      - damage-item: dice
        item-query: query-shields-wielded-cards
        halve-query: query-falling-halvings-with-two-items
        takes-rest: true # the half the faller doesn't take, odd point and all
        ignores-hardness: true
---

# Cushioning Shield

_Fighter bonus, shield mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Shield Focus|Shield Focus]], base attack bonus +6 or fighter level 4th

You let your shield absorb some of the damage from a fall.

**Benefit**: When you fall 10 or more feet, you can direct half of the falling damage you would take to your shield. This damage ignores the shield’s hardness.
