---
srd-type: "feat"
section: "Feats"
prerequisites: "Arcane Strike, ability to cast arcane spells."
status: draft
pi-review: 2026-11-06
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "When you damage a creature with a weapon strengthened by your Arcane Strike, it takes a –2 penalty on defenses against spells and spell-like abilities for 1 round."
cssclasses: [srd-card, srd-feat]
cards:
  - id: riving-strike
    name: "Riving Strike"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: arcane-strike
        count: 1
        as-of: levels
      - query: query-casts-spells
        query-params:
          casting: spell-type/arcane
        minimum: 1
        as-of: levels
---

# Riving Strike

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Arcane Strike|Arcane Strike]], ability to cast arcane spells

When you infuse your weapon with arcane might, your attacks make foes more susceptible to magic.

**Benefit**: When you damage a creature with a weapon strengthened by your Arcane Strike, it takes a –2 penalty on defenses against spells and spell-like abilities for 1 round.
