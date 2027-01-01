---
srd-type: "feat"
section: "Feats"
prerequisites: "Poised Bearing, base attack bonus +11 or fighter level 8th, armor training class feature, proficiency with heavy armor."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, armor-mastery]
kind: "Fighter bonus, armor mastery feat"
summary: "You treat your size as two categories larger for the purposes of determining the size of creatures against which you can attempt bull rush, drag, overrun, and trip combat maneuvers."
cssclasses: [srd-card, srd-feat]
cards:
  - id: imposing-bearing
    name: "Imposing Bearing"
    tags: [feat, fighter-bonus, armor-mastery, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: poised-bearing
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
          id: armor-proficiency-heavy
        count: 1
        as-of: levels
---

# Imposing Bearing

_Fighter bonus, armor mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Poised Bearing|Poised Bearing]], base attack bonus +11 or fighter level 8th, [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature, [[rangoric-srd/feats/Armor Proficiency (Heavy)|proficiency with heavy armor]]

Your armor allows you to push your opponents around.

**Benefit**: You treat your size as two categories larger for the purposes of determining the size of creatures against which you can attempt [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|bull rush]], [[rangoric-srd/combat/Combat Maneuvers#Drag|drag]], [[rangoric-srd/combat/Combat Maneuvers#Overrun|overrun]], and [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] combat maneuvers.
