---
srd-type: "feat"
section: "Feats"
prerequisites: "Point Blank Shot."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You can shoot or throw ranged weapons at an opponent engaged in melee without taking the standard –4 penalty on your attack roll."
cssclasses: [srd-card, srd-feat]
cards:
  - id: precise-shot
    name: "Precise Shot"
    tags: [combat-style/archery, combat-style/crossbow, combat-style/thrown-weapon, feat, fighter-bonus, magus-bonus, sorcerer-bonus/fey, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: point-blank-shot
        count: 1
        as-of: levels
---

# Precise Shot

_Fighter bonus feat_

- **Prerequisites** Point Blank Shot

**Benefit**: You can shoot or throw ranged weapons at an opponent engaged in melee without taking the standard –4 penalty on your attack roll.
