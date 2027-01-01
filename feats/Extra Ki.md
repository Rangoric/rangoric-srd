---
srd-type: "feat"
section: "Feats"
prerequisites: "Ki pool class feature."
status: draft
pi-review: 2026-11-08
kind: "Feat"
summary: "Your ki pool increases by 2."
cssclasses: [srd-card, srd-feat]
cards:
  - id: extra-ki
    name: "Extra Ki"
    tags: [feat]
    prerequisites:
      - query: query-ki-pools
        minimum: 1
        as-of: levels
    on: Ki Points
    type: untyped
    magnitude: 2
---

# Extra Ki

_Feat_

- **Prerequisites** [[rangoric-srd/rules/Ki Pool|Ki pool]] class feature

You can use your ki pool more times per day than most.

**Benefit**: Your ki pool increases by 2.

**Special**: You can gain Extra Ki multiple times. Its effects stack.
