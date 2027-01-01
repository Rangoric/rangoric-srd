---
srd-type: "feat"
section: "Feats"
prerequisites: "Cha 13, channel energy class feature."
status: draft
pi-review: 2026-11-06
kind: "Feat"
summary: "When you channel energy, you can choose a number of targets in the area up to your Charisma modifier. They aren’t affected by your channeled energy."
cssclasses: [srd-card, srd-feat]
cards:
  - id: selective-channeling
    name: "Selective Channeling"
    tags: [feat, unique]
    prerequisites:
      - query: query-charisma
        minimum: 13
        as-of: levels
      - query: query-channel-energy
        minimum: 1
        as-of: levels
---

# Selective Channeling

_Feat_

- **Prerequisites** Cha 13, [[rangoric-srd/combat/Combat Special Attacks#^channel-energy|channel energy]] class feature

You can choose whom to affect when you channel energy.

**Benefit**: When you channel energy, you can choose a number of targets in the area up to your Charisma modifier. They aren’t affected by your channeled energy.

**Normal**: Everything in the burst is affected when you channel energy; you choose only whether you are.
