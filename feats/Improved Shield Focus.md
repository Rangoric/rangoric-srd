---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus, base attack bonus +6."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You reduce the armor check penalty of any shield you are using by 1. You also use your character level in place of your base attack bonus for the purpose of shield mastery feat prerequisites."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-shield-focus
    name: "Improved Shield Focus"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shield-focus
        count: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 6
        as-of: levels
    on: Armor Check Penalty
    type: shield-reduction
    magnitude: 1
---

# Improved Shield Focus

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Shield Focus|Shield Focus]], base attack bonus +6

Your mastery makes the most of your shield.

**Benefit**: You reduce the armor check penalty of any shield you are using by 1. You also use your character level in place of your base attack bonus for the purpose of [[rangoric-srd/feats/Feats Overview#^shield-mastery-feats|shield mastery feat]] prerequisites.
