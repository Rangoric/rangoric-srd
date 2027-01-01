---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +1."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "When you are adjacent to an ally with this feat, the first time you melee attack an opponent, you can spend an immediate action to take a 5-foot step, even if you have otherwise moved this round."
cssclasses: [srd-card, srd-feat]
cards:
  - id: pack-attack
    name: "Pack Attack"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
---

# Pack Attack

_Fighter bonus, teamwork feat_

- **Prerequisites** Base attack bonus +1

You are skilled at surrounding your enemies.

**Benefit**: When you are adjacent to an ally with this feat, the first time you melee attack an opponent, you can spend an immediate action to take a [[rangoric-srd/combat/Combat Actions#Take 5-Foot Step|5-foot step]], even if you have otherwise moved this round.

**Normal**: You can take a 5-foot step only if you have not otherwise moved in a round.
