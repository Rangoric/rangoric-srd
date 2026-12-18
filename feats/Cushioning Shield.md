---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus, base attack bonus +6 or fighter level 4th."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
cards:
  - id: cushioning-shield
    name: "Cushioning Shield"
    tags: [feat, fighter-bonus, magus-bonus, shield-mastery, unique]
    prerequisites:
      - query: query-shield-mastery-focus
        minimum: 1
        as-of: levels
      - query: query-shield-mastery-attack-or-fighter-level
        query-params:
          attack: 6
          fighter: 4
        minimum: 1
        as-of: levels
    on: Falling Halvings # half the damage directed to the shield
    type: untyped
    magnitude: 1
    conditional-when-query: query-shield-mastery-shield
---

# Cushioning Shield

You let your shield absorb some of the damage from a fall.

**Prerequisites**: [[rangoric-srd/feats/Shield Focus|Shield Focus]], base attack bonus +6 or fighter level 4th.

**Benefit**: When you fall 10 or more feet, you can direct half of the falling damage you would take to your shield. This damage ignores the shield’s hardness.
