---
srd-type: "feat"
section: "Feats"
prerequisites: "Back to Back, Perception 5 ranks."
status: draft
pi-review: 2026-11-09
tags: [teamwork]
kind: "Teamwork feat"
summary: "While you are adjacent to an ally who is flanked and also has this feat, you can spend a swift action to gain a +2 bonus to AC against all flankers until the start of your next turn."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-back-to-back
    name: "Improved Back to Back"
    tags: [feat, teamwork, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: back-to-back
        count: 1
        as-of: levels
      - query: query-skill-ranks
        query-params:
          skill: Perception
        minimum: 5
        as-of: levels
---

# Improved Back to Back

_Teamwork feat_

- **Prerequisites** [[rangoric-srd/feats/Back to Back|Back to Back]], [[rangoric-srd/skills/Perception|Perception]] 5 ranks

After much practice, you and an ally have become adept at fighting in close proximity to one another.

**Benefit**: While you are adjacent to an ally who is [[rangoric-srd/combat/Combat Modifiers#Flanking|flanked]] and also has this feat, you can spend a swift action to gain a +2 bonus to AC against all flankers until the start of your next turn.
