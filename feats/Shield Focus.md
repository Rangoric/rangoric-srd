---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Proficiency, base attack bonus +1."
status: draft
pi-review: 2026-11-02
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "The AC bonus from any shield you are using increases by 1."
cssclasses: [srd-card, srd-feat]
cards:
  - id: shield-focus
    name: "Shield Focus"
    tags: [combat-style/weapon-and-shield, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shield-proficiency
        count: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
    on: Shield
    type: untyped
    magnitude: 1
    conditional-when-tags: shield
---

# Shield Focus

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Shield Proficiency|Shield Proficiency]], base attack bonus +1

You are skilled at deflecting blows with your shield.

**Benefit**: The AC bonus from any shield you are using increases by 1.
