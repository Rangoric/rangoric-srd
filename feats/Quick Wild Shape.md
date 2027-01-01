---
srd-type: "feat"
section: "Feats"
prerequisites: "Wild shape class feature, caster level 8th."
status: draft
pi-review: 2026-11-08
tags: [wild]
kind: "Wild feat"
summary: "You can wild shape as a move action or a swift action. However, you are limited to forms available to a druid two levels lower when changing form as a move action, or four levels lower as a swift action."
cssclasses: [srd-card, srd-feat]
cards:
  - id: quick-wild-shape
    name: "Quick Wild Shape"
    tags: [feat, unique]
    prerequisites:
      - query: query-either-card-by-id
        query-params:
          first: druid-wild-shape
          second: shifter-wild-shape
        minimum: 1
        as-of: levels
      - query: query-caster-level
        minimum: 8
        as-of: levels
---

# Quick Wild Shape

_Wild feat_

- **Prerequisites** [[rangoric-srd/classes/Druid#^druid-wild-shape|Wild shape]] class feature, caster level 8th

You sacrifice power for speed in changing form.

**Benefit**: You can wild shape as a move action or a swift action. However, you are limited to forms available to a druid two levels lower when changing form as a move action, or four levels lower as a swift action.

**Normal**: Changing form with [[rangoric-srd/classes/Druid#^druid-wild-shape|wild shape]] is a standard action.
