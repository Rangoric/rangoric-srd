---
srd-type: "feat"
section: "Feats"
prerequisites: "Armor Focus, base attack bonus +6, proficiency with selected armor."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "The armor check penalty of the selected armor decreases by 1 (to a minimum of 0). You also use your character level in place of your base attack bonus for the purpose of armor mastery feat prerequisites."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-armor-focus
    name: "Improved Armor Focus"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    pick-tags: [armor]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: armor-focus
        count: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 6
        as-of: levels
      - query: query-armor-proficient
        about: pick
        minimum: 1
        as-of: levels
    on: Armor Check Penalty
    type: armor-reduction
    magnitude: 1
    conditional-when-card: pick
---

# Improved Armor Focus

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Armor Focus|Armor Focus]], base attack bonus +6, proficiency with selected armor

Your mastery makes the most of your armor.

**Benefit**: The armor check penalty of the selected armor decreases by 1 (to a minimum of 0). You also use your character level in place of your base attack bonus for the purpose of [[rangoric-srd/feats/Feats Overview#^armor-mastery-feats|armor mastery feat]] prerequisites.

**Special**: You can gain this feat multiple times. Its effects do not stack. Each time you take the feat, it applies to a new type of armor.
