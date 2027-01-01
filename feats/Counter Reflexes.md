---
srd-type: "feat"
section: "Feats"
prerequisites: "Anticipate Dodge, Dodge, Mobility; base attack bonus +9, brawler level 6th, or monk level 6th."
status: draft
pi-review: 2026-11-08
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "Opponents with the Mobility feat do not gain the dodge bonus granted by that feat when they provoke attacks of opportunity by moving out of or within your threatened area."
cssclasses: [srd-card, srd-feat]
cards:
  - id: counter-reflexes # Mobility asks for it (query-weapon-mobility-counts); Underfoot's and Defended Movement's bonuses stay
    name: "Counter Reflexes"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: anticipate-dodge
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: dodge
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: mobility
        count: 1
        as-of: levels
      - query: query-mobile-opponent-training
        query-params:
          bab: 9
          level: 6
        minimum: 1
        as-of: levels
---

# Counter Reflexes

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Anticipate Dodge|Anticipate Dodge]], [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Mobility|Mobility]]; base attack bonus +9, [[rangoric-srd/classes/Brawler|brawler]] level 6th, or [[rangoric-srd/classes/Monk|monk]] level 6th

Your opponent’s advanced training in moving around you is surpassed only by your readiness for it.

**Benefit**: Opponents with the [[rangoric-srd/feats/Mobility|Mobility]] feat do not gain the dodge bonus granted by that feat when they provoke attacks of opportunity by moving out of or within your threatened area.
