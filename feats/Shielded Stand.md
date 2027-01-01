---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus, base attack bonus +3 or fighter level 1st."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
kind: "Fighter bonus, shield mastery feat"
summary: "As a swift action, you can prevent yourself or an adjacent ally from provoking an attack of opportunity when standing from prone or when picking up an object from the ground."
cssclasses: [srd-card, srd-feat]
cards:
  - id: shielded-stand
    name: "Shielded Stand"
    tags: [feat, fighter-bonus, magus-bonus, shield-mastery, unique]
    prerequisites:
      - query: query-shield-mastery-focus
        minimum: 1
        as-of: levels
      - query: query-shield-mastery-attack-or-fighter-level
        query-params:
          attack: 3
          fighter: 1
        minimum: 1
        as-of: levels
---

# Shielded Stand

_Fighter bonus, shield mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Shield Focus|Shield Focus]], base attack bonus +3 or fighter level 1st

You can cover an effort to regain your feet.

**Benefit**: As a [[rangoric-srd/combat/Swift Action|swift action]], you can prevent yourself or an adjacent ally from provoking an attack of opportunity when standing from [[rangoric-srd/rules/conditions/Prone (Condition)|prone]] or when picking up an object from the ground.
