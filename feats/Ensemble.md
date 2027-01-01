---
srd-type: "feat"
section: "Feats"
prerequisites: "Performance 5 ranks."
status: draft
pi-review: 2026-11-09
tags: [teamwork]
kind: "Teamwork feat"
summary: "When you are performing, allies within 20 feet who also have this feat can aid you with your Performance checks (including those made as part of bardic performance) as if they were using aid another as an immediate action."
cssclasses: [srd-card, srd-feat]
cards:
  - id: ensemble
    name: "Ensemble"
    tags: [feat, teamwork, unique]
    prerequisites:
      - query: query-performance-ranks-at-least
        query-params:
          ranks: 5
        minimum: 1
        as-of: levels
---

# Ensemble

_Teamwork feat_

- **Prerequisites** [[rangoric-srd/skills/Performance|Performance]] 5 ranks

You can create an ensemble of skilled and amateur performers to aid you in your performance.

**Benefit**: When you are performing, allies within 20 feet who also have this feat can aid you with your [[rangoric-srd/skills/Performance|Performance]] checks (including those made as part of [[rangoric-srd/classes/Bard#^bardic-music|bardic performance]]) as if they were using [[rangoric-srd/combat/Combat Special Attacks#Aid Another|aid another]] as an immediate action. The allies make their aid another rolls before you make your check. No more than four allies can grant you a bonus with aid another. Allies aiding you do not need to use the same category of the Performance skill that you are using in order to aid you.

**Special**: If you possess one or more levels of the [[rangoric-srd/classes/Bard|bard]] class, you can choose any one ally within 20 feet to be part of the ensemble. The ally is considered to have the Ensemble teamwork feat for the purposes of aiding your performance.
