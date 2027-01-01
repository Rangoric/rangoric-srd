---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus, Shield Material Expertise, base attack bonus +11 or fighter level 8th."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
kind: "Fighter bonus, shield mastery feat"
summary: "You can use the ability granted by Shield Material Expertise two additional times per day."
cssclasses: [srd-card, srd-feat]
cards:
  - id: shield-material-mastery
    name: "Shield Material Mastery"
    tags: [feat, fighter-bonus, magus-bonus, shield-mastery, unique]
    prerequisites:
      - query: query-shield-mastery-focus
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: shield-material-expertise
        count: 1
        as-of: levels
      - query: query-shield-mastery-attack-or-fighter-level
        query-params:
          attack: 11
          fighter: 8
        minimum: 1
        as-of: levels
---

# Shield Material Mastery

_Fighter bonus, shield mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Shield Focus|Shield Focus]], [[rangoric-srd/feats/Shield Material Expertise|Shield Material Expertise]], base attack bonus +11 or fighter level 8th

Your extraordinary understanding of the special materials from which your shield is made lets you take advantage of it more often.

**Benefit**: You can use the ability granted by Shield Material Expertise two additional times per day.
