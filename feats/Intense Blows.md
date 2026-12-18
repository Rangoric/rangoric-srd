---
srd-type: "feat"
section: "Feats"
prerequisites: "Str 13, Power Attack, base attack bonus +6 or fighter level 4th, armor training class feature, proficiency with heavy armor."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, armor-mastery]
cards:
  - id: intense-blows
    name: "Intense Blows"
    tags: [feat, fighter-bonus, armor-mastery, magus-bonus, unique]
    prerequisites:
      - query: query-strength
        minimum: 13
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: power-attack
        count: 1
        as-of: levels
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
          id: armor-proficiency-heavy
        count: 1
        as-of: levels
---

# Intense Blows

Your forceful blows and your armor’s weight make you more difficult to hinder in combat.

**Prerequisites**: Str 13, [[rangoric-srd/feats/Power Attack|Power Attack]], base attack bonus +6 or fighter level 4th, [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature, [[rangoric-srd/feats/Armor Proficiency (Heavy)|proficiency with heavy armor]].

**Benefit**: When you are using Power Attack, you gain a +1 bonus to your [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|CMD]] until the beginning of your next turn. When your base attack bonus reaches +4, and every 4 points thereafter, this bonus increases by another 1.
