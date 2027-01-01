---
srd-type: "feat"
section: "Feats"
prerequisites: "Witch level 10th."
status: draft
pi-review: 2026-11-08
kind: "Feat"
summary: "When you use one of your hexes (not a major hex or a grand hex) that targets a single creature, you can choose another creature within 30 feet of the first target to also be targeted by the hex."
cssclasses: [srd-card, srd-feat]
cards:
  - id: split-hex
    name: "Split Hex"
    tags: [feat, unique]
    prerequisites:
      - query: query-witch-level
        minimum: 10
        as-of: levels
---

# Split Hex

_Feat_

- **Prerequisites** [[rangoric-srd/classes/Witch|Witch]] level 10th

You can split the effect of one of your targeted hexes, affecting another creature you can see.

**Benefit**: When you use one of your hexes (not a major hex or a [[rangoric-srd/classes/Witch#^witch-grand-hex|grand hex]]) that targets a single creature, you can choose another creature within 30 feet of the first target to also be targeted by the hex.
