---
srd-type: "feat"
section: "Feats"
prerequisites: "Channel positive energy class feature."
status: draft
pi-review: 2026-11-06
kind: "Feat"
summary: "As a standard action, you can channel positive energy to make all undead within 30 feet fascinated for a number of rounds equal to your Charisma modifier (minimum 1)."
cssclasses: [srd-card, srd-feat]
cards:
  - id: life-lure
    name: "Life Lure"
    tags: [feat, unique]
    prerequisites:
      - query: query-channel-positive-energy
        minimum: 1
        as-of: levels
---

# Life Lure

_Feat_

- **Prerequisites** [[rangoric-srd/combat/Combat Special Attacks#^channel-energy|Channel positive energy]] class feature

Your channeled positive energy is irresistibly sweet to nearby undead.

**Benefit**: As a standard action, you can channel positive energy to make all undead within 30 feet [[rangoric-srd/rules/conditions/Fascinated (Condition)|fascinated]] for a number of rounds equal to your Charisma modifier (minimum 1). It attacks the Will of undead, its attack bonus 1/2 your effective cleric level + your Cha modifier, and undead it misses are unaffected. Channeling this way doesn’t heal or harm anything.
