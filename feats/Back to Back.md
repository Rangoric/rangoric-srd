---
srd-type: "feat"
section: "Feats"
prerequisites: "Perception 3 ranks."
status: draft
pi-review: 2026-11-09
tags: [teamwork]
kind: "Teamwork feat"
summary: "While you are flanked and adjacent to an ally with this feat, you receive a +2 circumstance bonus to AC against attacks from opponents flanking you."
cssclasses: [srd-card, srd-feat]
cards:
  - id: back-to-back
    name: "Back to Back"
    tags: [feat, teamwork, unique]
    prerequisites:
      - query: query-skill-ranks
        query-params:
          skill: Perception
        minimum: 3
        as-of: levels
---

# Back to Back

_Teamwork feat_

- **Prerequisites** [[rangoric-srd/skills/Perception|Perception]] 3 ranks

Your ally’s eyes are your own, and yours are his.

**Benefit**: While you are [[rangoric-srd/combat/Combat Modifiers#Flanking|flanked]] and adjacent to an ally with this feat, you receive a +2 circumstance bonus to AC against attacks from opponents flanking you.
