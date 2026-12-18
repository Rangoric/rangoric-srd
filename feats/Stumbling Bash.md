---
srd-type: "feat"
section: "Feats"
prerequisites: "Improved Shield Bash, Shield Focus, base attack bonus +6 or fighter level 4th."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
cards:
  - id: stumbling-bash
    name: "Stumbling Bash"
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
      - query: query-shield-mastery-attack-or-fighter-level
        query-params:
          attack: 6
          fighter: 4
        minimum: 1
        as-of: levels
---

# Stumbling Bash

Your shield bash causes your enemies to falter.

**Prerequisites**: [[rangoric-srd/feats/Improved Shield Bash|Improved Shield Bash]], [[rangoric-srd/feats/Shield Focus|Shield Focus]], base attack bonus +6 or fighter level 4th.

**Benefit**: Creatures struck by your shield bash take a –2 penalty to their AC until the end of your next turn.
