---
srd-type: "feat"
section: "Feats"
prerequisites: "Str 13, Intense Blows, Power Attack, base attack bonus +11 or fighter level 8th, armor training class feature, proficiency with heavy armor."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, armor-mastery]
kind: "Fighter bonus, armor mastery feat"
summary: "If you hit a creature that is no more than one size category larger than you with a Power Attack, the creature you attacked is also knocked off balance."
cssclasses: [srd-card, srd-feat]
cards:
  - id: knocking-blows
    name: "Knocking Blows"
    tags: [feat, fighter-bonus, armor-mastery, magus-bonus, unique]
    prerequisites:
      - query: query-strength
        minimum: 13
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: intense-blows
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: power-attack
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

# Knocking Blows

_Fighter bonus, armor mastery feat_

- **Prerequisites** Str 13, [[rangoric-srd/feats/Intense Blows|Intense Blows]], [[rangoric-srd/feats/Power Attack|Power Attack]], base attack bonus +11 or fighter level 8th, [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature, [[rangoric-srd/feats/Armor Proficiency (Heavy)|proficiency with heavy armor]]

The weight of your blows overwhelms your opponents.

**Benefit**: If you hit a creature that is no more than one size category larger than you with a Power Attack, the creature you attacked is also knocked off balance. Until the beginning of your next turn, it takes a –4 penalty to its [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|CMD]] against combat maneuvers that move it or knock it prone.
