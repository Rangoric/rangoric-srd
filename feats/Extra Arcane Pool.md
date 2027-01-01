---
srd-type: "feat"
section: "Feats"
prerequisites: "Arcane pool class feature."
status: draft
pi-review: 2026-11-10
kind: "Feat"
summary: "Your arcane pool increases by 2."
cssclasses: [srd-card, srd-feat]
cards:
  - id: extra-arcane-pool
    name: "Extra Arcane Pool"
    tags: [feat]
    pick-tags: [arcane-pool]
    prerequisites:
      - query: query-arcane-pool
        minimum: 1
        as-of: levels
    on: Arcane Pool Points
    type: untyped
    magnitude: 2
    for: pick
---

# Extra Arcane Pool

_Feat_

- **Prerequisites** [[rangoric-srd/classes/Magus#^magus-arcane-pool|Arcane pool]] class feature

You have learned how to draw more power from your arcane pool.

**Benefit**: Your [[rangoric-srd/classes/Magus#^magus-arcane-pool|arcane pool]] increases by 2.

**Special**: You can gain this feat multiple times. Its effects stack, granting you an increase to your arcane pool each time you take this feat.
