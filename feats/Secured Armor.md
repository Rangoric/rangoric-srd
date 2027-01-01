---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +11 or fighter level 8th, armor training class feature, proficiency with medium or heavy armor."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, armor-mastery]
kind: "Fighter bonus, armor mastery feat"
summary: "When you are hit by a confirmed critical hit or a sneak attack, there is a 25% chance that the critical hit or sneak attack is negated and damage is instead rolled normally."
cssclasses: [srd-card, srd-feat]
cards:
  - id: secured-armor
    name: "Secured Armor"
    tags: [feat, fighter-bonus, armor-mastery, magus-bonus, unique]
    prerequisites:
      - query: query-armor-mastery-attack-or-fighter-level
        query-params:
          attack: 11
          fighter: 8
        minimum: 1
        as-of: levels
      - query: query-armor-mastery-training
        minimum: 1
        as-of: levels
      - query: query-either-card-by-id
        query-params:
          first: armor-proficiency-medium
          second: armor-proficiency-heavy
        minimum: 1
        as-of: levels
---

# Secured Armor

_Fighter bonus, armor mastery feat_

- **Prerequisites** Base attack bonus +11 or fighter level 8th, [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature, proficiency with medium or heavy armor

You are adept at using your armor to cover your most vulnerable areas.

**Benefit**: When you are hit by a confirmed critical hit or a sneak attack, there is a 25% chance that the critical hit or sneak attack is negated and damage is instead rolled normally.

**Special**: This chance stacks with the light fortification and moderate fortification [[rangoric-srd/magic-items/armor-abilities/Fortification|armor special abilities]].
