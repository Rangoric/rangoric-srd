---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus, base attack bonus +6 or fighter level 4th, Sense Motive 1 rank."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
kind: "Fighter bonus, shield mastery feat"
summary: "You add your shield’s bonus to AC to the DC of feint attempts against you."
cssclasses: [srd-card, srd-feat]
cards:
  - id: feint-defender
    name: "Feint Defender"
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
      - query: query-skill-sense-motive-trained
        minimum: 1
        as-of: levels
---

# Feint Defender

_Fighter bonus, shield mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Shield Focus|Shield Focus]], base attack bonus +6 or fighter level 4th, [[rangoric-srd/skills/Sense Motive|Sense Motive]] 1 rank

You use your shield to conceal your own body language and keep your attention focused.

**Benefit**: You add your shield’s bonus to AC to the DC of [[rangoric-srd/combat/Combat Special Attacks#Feint|feint]] attempts against you.
