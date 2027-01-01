---
srd-type: "feat"
section: "Feats"
prerequisites: "Detect alignment class feature, caster level 6th."
status: draft
pi-review: 2026-11-10
kind: "Feat"
summary: "When using your detect alignment class feature, you may spend 3 rounds studying a creature within 60 feet. You cannot take any other actions while doing this. After that time has passed, you learn the alignment of the creature."
cssclasses: [srd-card, srd-feat]
cards:
  - id: eyes-of-judgment
    name: "Eyes of Judgment"
    tags: [feat, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: inquisitor-detect-alignment
        count: 1
        as-of: levels
      - query: query-caster-level
        minimum: 6
        as-of: levels
---

# Eyes of Judgment

_Feat_

- **Prerequisites** [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-detect-alignment|detect alignment]] class feature, caster level 6th

The true motives of creatures cannot escape your discerning gaze.

**Benefit**: When using your [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-detect-alignment|detect alignment]] class feature, you may spend 3 rounds studying a creature within 60 feet. You cannot take any other actions while doing this. After that time has passed, you learn the alignment of the creature.
