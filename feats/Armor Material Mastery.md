---
srd-type: "feat"
section: "Feats"
prerequisites: "Armor Material Expertise, base attack bonus +11 or fighter level 8th, armor training class feature."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, armor-mastery]
kind: "Fighter bonus, armor mastery feat"
summary: "You can use the ability granted by Armor Material Expertise two additional times per day."
cssclasses: [srd-card, srd-feat]
cards:
  - id: armor-material-mastery
    name: "Armor Material Mastery"
    tags: [feat, fighter-bonus, armor-mastery, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: armor-material-expertise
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
---

# Armor Material Mastery

_Fighter bonus, armor mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Armor Material Expertise|Armor Material Expertise]], base attack bonus +11 or fighter level 8th, [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature

You bring the most out of your armor’s special material.

**Benefit**: You can use the ability granted by Armor Material Expertise two additional times per day.
