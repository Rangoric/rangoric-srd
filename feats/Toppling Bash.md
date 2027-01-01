---
srd-type: "feat"
section: "Feats"
prerequisites: "Improved Shield Bash, Shield Focus, Stumbling Bash, base attack bonus +11 or fighter level 8th."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
kind: "Fighter bonus, shield mastery feat"
summary: "As a swift action when you hit a creature with a shield bash, you can attempt a trip combat maneuver against that creature at a –5 penalty."
cssclasses: [srd-card, srd-feat]
cards:
  - id: toppling-bash
    name: "Toppling Bash"
    tags: [feat, fighter-bonus, magus-bonus, shield-mastery, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: improved-shield-bash
        count: 1
        as-of: levels
      - query: query-shield-mastery-focus
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: stumbling-bash
        count: 1
        as-of: levels
      - query: query-shield-mastery-attack-or-fighter-level
        query-params:
          attack: 11
          fighter: 8
        minimum: 1
        as-of: levels
---

# Toppling Bash

_Fighter bonus, shield mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Improved Shield Bash|Improved Shield Bash]], [[rangoric-srd/feats/Shield Focus|Shield Focus]], [[rangoric-srd/feats/Stumbling Bash|Stumbling Bash]], base attack bonus +11 or fighter level 8th

Your shield bash throws your enemies off balance.

**Benefit**: As a [[rangoric-srd/combat/Swift Action|swift action]] when you hit a creature with a shield bash, you can attempt a [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] combat maneuver against that creature at a –5 penalty. This does not provoke an attack of opportunity, and if your attempt fails by 10 or more, you are not knocked prone.
