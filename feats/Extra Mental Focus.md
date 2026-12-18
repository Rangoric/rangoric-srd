---
srd-type: "feat"
section: "Feats"
prerequisites: "Mental focus class feature."
status: draft
pi-review: 2026-11-17
cards:
  - id: extra-mental-focus
    name: "Extra Mental Focus"
    tags: [feat, unique]
    pick-tags: [mental-focus-pool]
    prerequisites:
      - query: query-mental-focus-pool
        minimum: 1
        as-of: levels
    on: Mental Focus Points
    type: untyped
    magnitude: 2
    for: pick
---

# Extra Mental Focus

You possess increased mental focus.

**Prerequisites**: [[rangoric-srd/classes/Occultist#^occultist-mental-focus|mental focus]] class feature.

**Benefit**: You gain 2 additional points of mental focus.
