---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +9, bite attack."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "Whenever you are flanking with an ally who also has this feat, as a swift action you can make a bite attack against the opponent you and your ally are flanking."
cssclasses: [srd-card, srd-feat]
cards:
  - id: snapping-flank
    name: "Snapping Flank"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-base-attack-bonus
        minimum: 9
        as-of: levels
      - query: query-natural-weapons-of-kind
        query-params:
          kind: natural-weapon/bite
        minimum: 1
        as-of: levels
---

# Snapping Flank

_Fighter bonus, teamwork feat_

- **Prerequisites** Base attack bonus +9, bite attack

You can make a swift bite attack against a flanked foe.

**Benefit**: Whenever you are [[rangoric-srd/combat/Combat Modifiers#Flanking|flanking]] with an ally who also has this feat, as a swift action you can make a bite attack against the opponent you and your ally are flanking.
