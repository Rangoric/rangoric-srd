---
srd-type: "feat"
section: "Feats"
prerequisites: "Channel energy class feature."
status: draft
pi-review: 2026-11-06
kind: "Feat"
summary: "The attack bonus of your channel energy is 2 higher."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-channel
    name: "Improved Channel"
    tags: [feat, unique]
    prerequisites:
      - query: query-channel-energy
        minimum: 1
        as-of: levels
    on: Channel Energy Attack
    type: untyped
    magnitude: 2
---

# Improved Channel

_Feat_

- **Prerequisites** [[rangoric-srd/combat/Combat Special Attacks#^channel-energy|Channel energy]] class feature

Your channeled energy is harder to resist.

**Benefit**: The attack bonus of your channel energy is 2 higher.
