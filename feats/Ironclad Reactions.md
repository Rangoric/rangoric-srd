---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +6 or fighter level 4th, armor training class feature, proficiency with medium armor."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, armor-mastery]
kind: "Fighter bonus, armor mastery feat"
summary: "Once per round when a foe successfully hits you with an attack of opportunity, you can expend a use of an attack of opportunity to take a 5-foot step. You can do this even if you have already taken a 5-foot step."
cssclasses: [srd-card, srd-feat]
cards:
  - id: ironclad-reactions
    name: "Ironclad Reactions"
    tags: [feat, fighter-bonus, armor-mastery, magus-bonus, unique]
    prerequisites:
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
          id: armor-proficiency-medium
        count: 1
        as-of: levels
---

# Ironclad Reactions

_Fighter bonus, armor mastery feat_

- **Prerequisites** Base attack bonus +6 or fighter level 4th, [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature, [[rangoric-srd/feats/Armor Proficiency (Medium)|proficiency with medium armor]]

You are able to quickly react to attacks.

**Benefit**: Once per round when a foe successfully hits you with an attack of opportunity, you can expend a use of an attack of opportunity to take a 5-foot step. You can do this even if you have already taken a 5-foot step.
