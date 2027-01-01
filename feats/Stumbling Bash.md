---
srd-type: "feat"
section: "Feats"
prerequisites: "Improved Shield Bash, Shield Focus, base attack bonus +6 or fighter level 4th."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
kind: "Fighter bonus, shield mastery feat"
summary: "Creatures struck by your shield bash take a –2 penalty to their AC until the end of your next turn."
cssclasses: [srd-card, srd-feat]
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
  - id: stumbling-bash-penalty # on a creature the shield bash hit, until the end of the basher's next turn: one round of the basher's (workshop #1845)
    name: "Stumbling Bash Penalty"
    tags: [penalty] # not unique: each hit leaves its own, with its own time (workshop #1846)
    on: AC
    type: stumbling-bash # its own type, read best-of: two hits are -2, not -4
    magnitude: -2
    scalars:
      - id: rounds
        start: 1
    ends-at: turn-end # one round of the basher's, held at 0 through its next turn and removed at that turn's end (workshop #2194)
    each-round:
      - count-down: rounds
---

# Stumbling Bash

_Fighter bonus, shield mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Improved Shield Bash|Improved Shield Bash]], [[rangoric-srd/feats/Shield Focus|Shield Focus]], base attack bonus +6 or fighter level 4th

Your shield bash causes your enemies to falter.

**Benefit**: Creatures struck by your shield bash take a –2 penalty to their AC until the end of your next turn.
