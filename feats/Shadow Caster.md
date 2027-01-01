---
srd-type: "feat"
section: "Feats"
prerequisites: "Caster level 1st, drow."
status: draft
pi-review: 2026-11-12
tags: [ancestry-feat]
kind: "Ancestry feat"
summary: "When you cast spells of the shadow subschool or spells with the darkness descriptor, you are considered two levels higher when determining the duration of those spells."
cssclasses: [srd-card, srd-feat]
cards:
  - id: shadow-caster
    name: "Shadow Caster"
    tags: [ancestry-feat, feat, unique]
    prerequisites:
      - query: query-caster-level
        minimum: 1
        as-of: levels
      - query: query-ancestry-drow
        count: 1
        as-of: levels
---

# Shadow Caster

_Ancestry feat_

- **Prerequisites** Caster level 1st, [[rangoric-srd/ancestries/Drow|drow]]

Your command over shadow and darkness create longer-lasting spell effects.

**Benefit**: When you cast spells of the shadow subschool or spells with the darkness descriptor, you are considered two levels higher when determining the duration of those spells.
