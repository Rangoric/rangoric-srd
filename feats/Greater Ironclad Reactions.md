---
srd-type: "feat"
section: "Feats"
prerequisites: "Combat Reflexes, Ironclad Reactions, base attack bonus +11 or fighter level 8th, armor training class feature, proficiency with medium armor."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, armor-mastery]
kind: "Fighter bonus, armor mastery feat"
summary: "You can use Ironclad Reactions more than once per round, but not more than once for each act you take that provokes an attack of opportunity. Each 5-foot step you take still counts as expending one use of an attack of opportunity."
cssclasses: [srd-card, srd-feat]
cards:
  - id: greater-ironclad-reactions
    name: "Greater Ironclad Reactions"
    tags: [feat, fighter-bonus, armor-mastery, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: combat-reflexes
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: ironclad-reactions
        count: 1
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
          id: armor-proficiency-medium
        count: 1
        as-of: levels
---

# Greater Ironclad Reactions

_Fighter bonus, armor mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Combat Reflexes|Combat Reflexes]], [[rangoric-srd/feats/Ironclad Reactions|Ironclad Reactions]], base attack bonus +11 or fighter level 8th, [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature, [[rangoric-srd/feats/Armor Proficiency (Medium)|proficiency with medium armor]]

You are able to quickly react to attacks.

**Benefit**: You can use Ironclad Reactions more than once per round, but not more than once for each act you take that provokes an attack of opportunity. Each 5-foot step you take still counts as expending one use of an attack of opportunity.
