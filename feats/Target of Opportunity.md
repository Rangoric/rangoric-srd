---
srd-type: "feat"
section: "Feats"
prerequisites: "Point Blank Shot, base attack bonus +6."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "When an ally who also has this feat makes a ranged attack and hits an opponent within 30 feet of you, you can spend an immediate action to make a single ranged attack against that opponent."
cssclasses: [srd-card, srd-feat]
cards:
  - id: target-of-opportunity
    name: "Target of Opportunity"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: point-blank-shot
        count: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 6
        as-of: levels
---

# Target of Opportunity

_Fighter bonus, teamwork feat_

- **Prerequisites** [[rangoric-srd/feats/Point Blank Shot|Point Blank Shot]], base attack bonus +6

You and your allies pelt your enemies with a deadly barrage of missiles.

**Benefit**: When an ally who also has this feat makes a ranged attack and hits an opponent within 30 feet of you, you can spend an immediate action to make a single ranged attack against that opponent. Your ranged weapon must be in hand, loaded, and ready to be fired or thrown for you to make the ranged attack.
