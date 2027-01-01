---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus, base attack bonus +6 or fighter level 4th."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
kind: "Fighter bonus, shield mastery feat"
summary: "You gain a +2 bonus to your AC against attacks of opportunity."
cssclasses: [srd-card, srd-feat]
cards:
  - id: defended-movement
    name: "Defended Movement"
    tags: [feat, fighter-bonus, magus-bonus, shield-mastery, unique]
    prerequisites:
      - query: query-shield-mastery-focus
        minimum: 1
        as-of: levels
      - query: query-shield-mastery-attack-or-fighter-level
        query-params:
          attack: 6
          fighter: 4
        minimum: 1
        as-of: levels
    on: AC
    type: untyped
    magnitude: 2
    for-tags: attack-of-opportunity
    conditional-when-query: query-shield-mastery-shield
---

# Defended Movement

_Fighter bonus, shield mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Shield Focus|Shield Focus]], base attack bonus +6 or fighter level 4th

You deftly block attacks with your shield while moving through battle.

**Benefit**: You gain a +2 bonus to your AC against attacks of opportunity.

**Special**: Defended Movement counts as both [[rangoric-srd/feats/Dodge|Dodge]] and [[rangoric-srd/feats/Mobility|Mobility]] for the purposes of feats that have Dodge and Mobility as prerequisites.
