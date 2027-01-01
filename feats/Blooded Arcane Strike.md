---
srd-type: "feat"
section: "Feats"
prerequisites: "Arcane Strike, ability to cast arcane spells, bloodrage class feature."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "While you are bloodraging, you don’t need to spend a swift action to use your Arcane Strike—it is always in effect."
cssclasses: [srd-card, srd-feat]
cards:
  - id: blooded-arcane-strike
    name: "Blooded Arcane Strike"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: arcane-strike
        count: 1
        as-of: levels
      - query: query-casts-spells
        query-params:
          casting: spell-type/arcane
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: bloodrager-bloodrage
        count: 1
        as-of: levels
---

# Blooded Arcane Strike

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Arcane Strike|Arcane Strike]], ability to cast arcane spells, [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodrage|bloodrage]] class feature

Arcane energy guides your devastating attack.

**Benefit**: While you are [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodrage|bloodraging]], you don’t need to spend a swift action to use your [[rangoric-srd/feats/Arcane Strike|Arcane Strike]]—it is always in effect. When you use this ability with [[rangoric-srd/feats/Vital Strike|Vital Strike]], [[rangoric-srd/feats/Improved Vital Strike|Improved Vital Strike]], or [[rangoric-srd/feats/Greater Vital Strike|Greater Vital Strike]], the bonus on damage rolls for Arcane Strike is multiplied by the number of times (two, three, or four) you roll damage dice for one of those feats.
