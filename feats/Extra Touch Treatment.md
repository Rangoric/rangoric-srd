---
srd-type: "feat"
section: "Feats"
prerequisites: "Touch treatment class feature."
status: draft
pi-review: 2026-11-17
kind: "Feat"
summary: "You can use touch treatment two additional times per day."
cssclasses: [srd-card, srd-feat]
cards:
  - id: extra-touch-treatment
    name: "Extra Touch Treatment"
    tags: [feat, unique]
    pick-tags: [touch-treatment-pool]
    prerequisites:
      - query: query-touch-treatment-pool
        minimum: 1
        as-of: levels
    on: Touch Treatment Uses
    type: untyped
    magnitude: 2
    for: pick
---

# Extra Touch Treatment

_Feat_

- **Prerequisites** [[rangoric-srd/classes/Mesmerist#^mesmerist-touch-treatment|touch treatment]] class feature

You can use your touch treatment more often.

**Benefit**: You can use touch treatment two additional times per day.
