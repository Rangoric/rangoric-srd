---
srd-type: "feat"
section: "Feats"
prerequisites: "Mesmerist trick class feature."
status: draft
pi-review: 2026-11-17
kind: "Feat"
summary: "You can implant two additional mesmerist tricks per day."
cssclasses: [srd-card, srd-feat]
cards:
  - id: extra-mesmerist-tricks
    name: "Extra Mesmerist Tricks"
    tags: [feat]
    pick-tags: [mesmerist-trick-pool]
    prerequisites:
      - query: query-mesmerist-trick-pool
        minimum: 1
        as-of: levels
    on: Mesmerist Trick Uses
    type: untyped
    magnitude: 2
    for: pick
---

# Extra Mesmerist Tricks

_Feat_

- **Prerequisites** [[rangoric-srd/classes/Mesmerist#^mesmerist-tricks|mesmerist trick]] class feature

You can use your mesmerist tricks more often.

**Benefit**: You can implant two additional mesmerist tricks per day.

**Special**: You can gain Extra Mesmerist Tricks multiple times. Its effects stack.
