---
srd-type: "feat"
section: "Feats"
prerequisites: "Bardic performance class feature."
status: draft
pi-review: 2026-11-08
kind: "Feat"
summary: "You can use bardic performance for 6 additional rounds per day."
cssclasses: [srd-card, srd-feat]
cards:
  - id: extra-performance
    name: "Extra Performance"
    tags: [feat]
    pick-tags: [bardic-performance]
    prerequisites:
      - query: query-bardic-performance
        minimum: 1
        as-of: levels
    on: Bardic Performance Rounds
    type: untyped
    magnitude: 6
    for: pick
---

# Extra Performance

_Feat_

- **Prerequisites** [[rangoric-srd/classes/Bard#^bardic-music|Bardic performance]] class feature

You can use your bardic performance ability more often than normal.

**Benefit**: You can use bardic performance for 6 additional rounds per day.

**Special**: You can gain Extra Performance multiple times. Its effects stack.
