---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +6 or fighter level 4th, armor training class feature, proficiency with medium or heavy armor."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, armor-mastery]
kind: "Fighter bonus, armor mastery feat"
summary: "You treat your size as one category larger for the purposes of determining the size of creatures against which you can attempt bull rush, drag, overrun, and trip combat maneuvers."
cssclasses: [srd-card, srd-feat]
cards:
  - id: poised-bearing
    name: "Poised Bearing"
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
      - query: query-either-card-by-id
        query-params:
          first: armor-proficiency-medium
          second: armor-proficiency-heavy
        minimum: 1
        as-of: levels
---

# Poised Bearing

_Fighter bonus, armor mastery feat_

- **Prerequisites** Base attack bonus +6 or fighter level 4th, [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature, proficiency with medium or heavy armor

Your armor’s weight gives you stable footing.

**Benefit**: You treat your size as one category larger for the purposes of determining the size of creatures against which you can attempt [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|bull rush]], [[rangoric-srd/combat/Combat Maneuvers#Drag|drag]], [[rangoric-srd/combat/Combat Maneuvers#Overrun|overrun]], and [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] combat maneuvers.
