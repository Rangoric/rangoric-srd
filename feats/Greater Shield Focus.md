---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus, Shield Proficiency, base attack bonus +1, fighter level 8th."
status: draft
pi-review: 2026-11-02
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "The AC bonus from any shield you are using increases by 1 more. This stacks with Shield Focus."
cssclasses: [srd-card, srd-feat]
cards:
  - id: greater-shield-focus
    name: "Greater Shield Focus"
    tags: [combat-style-level/weapon-and-shield-10, combat-style-level/weapon-and-shield-6, combat-style/weapon-and-shield, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id # Shield Focus itself: not a shield mastery feat, so armor training doesn't stand in
        query-params:
          id: shield-focus
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: shield-proficiency
        count: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
      - query: query-feat-fighter-level
        minimum: 8
        as-of: levels
    on: Shield
    type: untyped
    magnitude: 1
    conditional-when-tags: shield
---

# Greater Shield Focus

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Shield Focus|Shield Focus]], [[rangoric-srd/feats/Shield Proficiency|Shield Proficiency]], base attack bonus +1, fighter level 8th

You are skilled at deflecting blows with your shield.

**Benefit**: The AC bonus from any shield you are using increases by 1 more. This stacks with Shield Focus.
