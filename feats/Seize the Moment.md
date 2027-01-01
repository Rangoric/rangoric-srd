---
srd-type: "feat"
section: "Feats"
prerequisites: "Combat Reflexes, Improved Critical."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "When an ally who also has this feat confirms a critical hit against an opponent that you also threaten, you can make an attack of opportunity against that opponent."
cssclasses: [srd-card, srd-feat]
cards:
  - id: seize-the-moment
    name: "Seize the Moment"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: combat-reflexes
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: improved-critical
        count: 1
        as-of: levels
---

# Seize the Moment

_Fighter bonus, teamwork feat_

- **Prerequisites** [[rangoric-srd/feats/Combat Reflexes|Combat Reflexes]], [[rangoric-srd/feats/Improved Critical|Improved Critical]]

You and your allies are poised to pounce whenever one of you scores a telling blow.

**Benefit**: When an ally who also has this feat confirms a [[rangoric-srd/combat/Combat Actions#^critical-hits|critical hit]] against an opponent that you also threaten, you can make an [[rangoric-srd/combat/Combat Initiative and Attacks of Opportunity#Attacks of Opportunity|attack of opportunity]] against that opponent.
