---
srd-type: "feat"
section: "Feats"
prerequisites: "Armor Proficiency (Light), caster level 3rd."
status: draft
pi-review: 2026-11-06
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "As a swift action, reduce the arcane spell failure chance from the armor you are wearing by 10% for any spells you cast this round."
cssclasses: [srd-card, srd-feat]
cards:
  - id: arcane-armor-training
    name: "Arcane Armor Training"
    tags: [feat, fighter-bonus, magus-bonus, sorcerer-bonus/rakshasa, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: armor-proficiency-light
        count: 1
        as-of: levels
      - query: query-caster-level
        minimum: 3
        as-of: levels
---

# Arcane Armor Training

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Armor Proficiency (Light)|Armor Proficiency (Light)]], caster level 3rd

You have learned how to cast spells while wearing armor.

**Benefit**: As a swift action, reduce the [[rangoric-srd/equipment/Equipment Armor|arcane spell failure]] chance from the armor you are wearing by 10% for any spells you cast this round.
