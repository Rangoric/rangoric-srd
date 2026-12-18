---
srd-type: "feat"
section: "Feats"
prerequisites: "Perception 3 ranks."
status: draft
pi-review: 2026-11-09
tags: [teamwork]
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

Your ally’s eyes are your own, and yours are his.

**Prerequisites**: [[rangoric-srd/skills/Perception|Perception]] 3 ranks.

**Benefit**: While you are [[rangoric-srd/combat/Combat Modifiers#Flanking|flanked]] and adjacent to an ally with this feat, you receive a +2 circumstance bonus to AC against attacks from opponents flanking you.
