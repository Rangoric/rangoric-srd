---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus; base attack bonus +3 or fighter level 1st; proficiency with light shields, heavy shields, or tower shields."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
cards:
  - id: shield-brace
    name: "Shield Brace"
    tags: [feat, fighter-bonus, shield-mastery, unique]
    prerequisites:
      - query: query-shield-mastery-focus
        minimum: 1
      - query: query-shield-mastery-attack-or-fighter-level
        query-params:
          attack: 3
          fighter: 1
        minimum: 1
      - query: query-card-by-id
        query-params:
          id: shield-proficiency
        count: 1
---

# Shield Brace

You’ve mastered the art of balancing a pole arm’s weight against a shield’s stability.

**Prerequisites**: [[rangoric-srd/feats/Shield Focus|Shield Focus]]; base attack bonus +3 or fighter level 1st; proficiency with light shields, heavy shields, or tower shields.

**Benefit**: You can use a two-handed weapon sized appropriately for you from the pole arms or spears [[rangoric-srd/equipment/Equipment Weapons#^weapon-groups|weapon group]] while also using a light, heavy, or tower shield with which you are proficient. The shield’s armor check penalty (if any) applies to attacks made with the weapon.
