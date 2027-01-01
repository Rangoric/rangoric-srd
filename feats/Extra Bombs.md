---
srd-type: "feat"
section: "Feats"
prerequisites: "Bomb class feature."
status: draft
pi-review: 2026-11-10
kind: "Feat"
summary: "You can throw two additional bombs per day."
cssclasses: [srd-card, srd-feat]
cards:
  - id: extra-bombs
    name: "Extra Bombs"
    tags: [feat]
    pick-tags: [bomb-pool]
    prerequisites:
      - query: query-bomb-pool
        minimum: 1
        as-of: levels
    on: Bombs per Day
    type: untyped
    magnitude: 2
    for: pick
---

# Extra Bombs

_Feat_

- **Prerequisites** [[rangoric-srd/classes/Alchemist#^alchemist-bomb|Bomb]] class feature

You can throw more bombs per day.

**Benefit**: You can throw two additional [[rangoric-srd/classes/Alchemist#^alchemist-bomb|bombs]] per day.

**Special**: You can gain Extra Bombs multiple times. Its effects stack.
