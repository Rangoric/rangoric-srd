---
srd-type: "feat"
section: "Feats"
prerequisites: "Arcane Armor Training, Armor Proficiency (Medium), caster level 7th."
status: draft
pi-review: 2026-11-08
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "As a swift action, reduce the arcane spell failure chance from the armor you are wearing by 20% for any spells you cast this round. This bonus replaces, and does not stack with, the bonus granted by Arcane Armor Training."
cssclasses: [srd-card, srd-feat]
cards:
  - id: arcane-armor-mastery
    name: "Arcane Armor Mastery"
    tags: [feat, fighter-bonus, magus-bonus, sorcerer-bonus/rakshasa, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: arcane-armor-training
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: armor-proficiency-medium
        count: 1
        as-of: levels
      - query: query-caster-level
        minimum: 7
        as-of: levels
---

# Arcane Armor Mastery

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Arcane Armor Training|Arcane Armor Training]], [[rangoric-srd/feats/Armor Proficiency (Medium)|Armor Proficiency (Medium)]], caster level 7th

You have mastered the ability to cast spells while wearing armor.

**Benefit**: As a swift action, reduce the [[rangoric-srd/equipment/Equipment Armor|arcane spell failure]] chance from the armor you are wearing by 20% for any spells you cast this round. This bonus replaces, and does not stack with, the bonus granted by [[rangoric-srd/feats/Arcane Armor Training|Arcane Armor Training]].
