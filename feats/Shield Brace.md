---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus; base attack bonus +3 or fighter level 1st; proficiency with light shields, heavy shields, or tower shields."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
kind: "Fighter bonus, shield mastery feat"
summary: "You can use a two-handed weapon sized appropriately for you from the pole arms or spears weapon group while also using a light, heavy, or tower shield with which you are proficient."
cssclasses: [srd-card, srd-feat]
cards:
  - id: shield-brace
    name: "Shield Brace"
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
      - query: query-card-by-id
        query-params:
          id: shield-proficiency
        count: 1
        as-of: levels
  - id: query-shield-brace-shield # 1 with Shield Brace and a proficient light, heavy or tower shield held
    name: "Shield Brace Shield"
    tags: [query]
    steps:
      - count-cards-by-tags: [shield, held]
      - at-most: 1
      - multiply-query: query-shield-mastery-shield
      - multiply-query: query-card-by-id
        query-params:
          id: shield-brace
  - id: query-weapon-shield-brace # 1 for a two-handed pole arm or spear made for the wielder, braced on the shield
    name: "Shield Brace"
    tags: [query]
    steps:
      - count-subject-tags: [two-handed, weapon-group/pole-arms]
      - count-subject-tags: [two-handed, weapon-group/spears]
      - at-most: 1
      - multiply-query: query-weapon-made-for-wielder
      - multiply-query: query-shield-brace-shield
  - id: query-weapon-shield-brace-penalty # the shield's armor check penalty on a braced attack
    name: "Shield Brace Penalty"
    tags: [query]
    steps:
      - add-query: query-shield-check-penalty
      - multiply-query: query-weapon-shield-brace
---

# Shield Brace

_Fighter bonus, shield mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Shield Focus|Shield Focus]]; base attack bonus +3 or fighter level 1st; proficiency with light shields, heavy shields, or tower shields

You’ve mastered the art of balancing a pole arm’s weight against a shield’s stability.

**Benefit**: You can use a two-handed weapon sized appropriately for you from the pole arms or spears [[rangoric-srd/equipment/Equipment Weapons#^weapon-groups|weapon group]] while also using a light, heavy, or tower shield with which you are proficient. The shield’s armor check penalty (if any) applies to attacks made with the weapon.
