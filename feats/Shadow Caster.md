---
srd-type: "feat"
section: "Feats"
prerequisites: "Caster level 1st, drow."
status: draft
pi-review: 2026-11-12
tags: [ancestry-feat]
cards:
  - id: shadow-caster
    name: "Shadow Caster"
    tags: [ancestry-feat, feat, unique]
    prerequisites:
      - query: query-caster-level
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: drow
        count: 1
        as-of: levels
---

# Shadow Caster

Your command over shadow and darkness create longer-lasting spell effects.

**Prerequisites**: Caster level 1st, [[rangoric-srd/ancestries/Drow|drow]].

**Benefit**: When you cast spells of the shadow subschool or spells with the darkness descriptor, you are considered two levels higher when determining the duration of those spells.
