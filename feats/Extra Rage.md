---
srd-type: "feat"
section: "Feats"
prerequisites: "Rage class feature."
status: draft
pi-review: 2026-11-07
kind: "Feat"
summary: "You can rage for 6 additional rounds per day."
cssclasses: [srd-card, srd-feat]
cards:
  - id: extra-rage
    name: "Extra Rage"
    tags: [feat]
    pick-tags: [rage]
    prerequisites:
      - query: query-rage
        minimum: 1
        as-of: levels
    on: Rage Rounds
    type: untyped
    magnitude: 6
    for: pick
---

# Extra Rage

_Feat_

- **Prerequisites** [[rangoric-srd/classes/Barbarian#^barbarian-rage|Rage]] class feature

You can use your rage ability more than normal.

**Benefit**: You can [[rangoric-srd/classes/Barbarian#^barbarian-rage|rage]] for 6 additional rounds per day.

**Special**: You can gain Extra Rage multiple times. Its effects stack.
