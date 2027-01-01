---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus, base attack bonus +3 or fighter level 1st."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
kind: "Fighter bonus, shield mastery feat"
summary: "You reduce the arcane spell failure of any shield you use by 15% (to a minimum of 0%). Using a shield does not prevent you from completing somatic spell components with the hand wielding the shield."
cssclasses: [srd-card, srd-feat]
cards:
  - id: shielded-mage
    name: "Shielded Mage"
    tags: [feat, fighter-bonus, magus-bonus, shield-mastery, unique]
    prerequisites:
      - query: query-shield-mastery-focus
        minimum: 1
        as-of: levels
      - query: query-shield-mastery-attack-or-fighter-level
        query-params:
          attack: 3
          fighter: 1
        minimum: 1
        as-of: levels
---

# Shielded Mage

_Fighter bonus, shield mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Shield Focus|Shield Focus]], base attack bonus +3 or fighter level 1st

You have learned how to cast spells from behind the safety of a shield.

**Benefit**: You reduce the arcane spell failure of any shield you use by 15% (to a minimum of 0%). Using a shield does not prevent you from completing somatic spell components with the hand wielding the shield.
