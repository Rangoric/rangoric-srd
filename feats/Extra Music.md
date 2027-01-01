---
srd-type: "feat"
section: "Feats"
prerequisites: "Bardic music."
status: draft
pi-review: scanned 2026-10-15
kind: "Feat"
summary: "You can use your bardic music four extra times per day."
cssclasses: [srd-card, srd-feat]
cards:
  - id: extra-music
    name: "Extra Music"
    tags: [feat]
    pick-tags: [bardic-performance]
    prerequisites:
      - query: query-bardic-performance
        minimum: 1
        as-of: levels
    on: Bardic Performance Rounds
    type: untyped
    magnitude: 12
    for: pick
---

# Extra Music

_Feat_

- **Prerequisites** Bardic music

**Benefit**: You can use your bardic music four extra times per day.

**Normal**: Bards without the Extra Music feat can use bardic music once per day per level.

**Special**: You can gain this feat multiple times, adding another four uses of bardic music each time.
