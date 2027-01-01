---
srd-type: "feat"
section: "Feats"
prerequisites: "Split Hex, caster level 18th."
status: draft
pi-review: 2026-11-08
kind: "Feat"
summary: "When you use one of your major hexes (not a grand hex) that targets a creature, you can choose another creature within 30 feet of the first target to also be targeted by the major hex."
cssclasses: [srd-card, srd-feat]
cards:
  - id: split-major-hex
    name: "Split Major Hex"
    tags: [feat, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: split-hex
        count: 1
        as-of: levels
      - query: query-caster-level
        minimum: 18
        as-of: levels
---

# Split Major Hex

_Feat_

- **Prerequisites** [[rangoric-srd/feats/Split Hex|Split Hex]], caster level 18th

You can split the effect of one of your targeted hexes, affecting another creature you can see.

**Benefit**: When you use one of your [[rangoric-srd/classes/Witch#^witch-major-hex|major hexes]] (not a grand hex) that targets a creature, you can choose another creature within 30 feet of the first target to also be targeted by the major hex.
