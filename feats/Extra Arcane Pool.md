---
srd-type: "feat"
section: "Feats"
prerequisites: "Arcane pool class feature."
status: draft
pi-review: 2026-11-10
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

You have learned how to draw more power from your arcane pool.

**Prerequisites**: [[rangoric-srd/classes/Magus#^magus-arcane-pool|Arcane pool]] class feature.

**Benefit**: Your [[rangoric-srd/classes/Magus#^magus-arcane-pool|arcane pool]] increases by 2.

**Special**: You can gain this feat multiple times. Its effects stack, granting you an increase to your arcane pool each time you take this feat.
